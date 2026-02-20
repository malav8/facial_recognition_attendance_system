import frappe
import base64
import numpy as np
import cv2
import os
import tempfile
from deepface import DeepFace
from datetime import datetime


def get_all_employee_faces():
    """
    Fetch all employees who have a face image attached.
    Face image is stored as a File attached to Employee with
    a specific naming convention: 'face_<employee_id>.jpg'
    """
    employees = frappe.get_all(
        "Employee",
        filters={"status": "Active"},
        fields=["name", "employee_name", "face_image"]
    )
    return [e for e in employees if e.get("face_image")]


def base64_to_cv2(base64_str: str):
    """Convert base64 image from browser to OpenCV frame."""
    # Remove data:image/jpeg;base64, prefix if present
    if "," in base64_str:
        base64_str = base64_str.split(",")[1]
    img_bytes = base64.b64decode(base64_str)
    np_arr = np.frombuffer(img_bytes, np.uint8)
    frame = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)
    return frame


def get_face_image_path(file_url: str):
    """Convert Frappe file URL to absolute server path."""
    site_path = frappe.get_site_path()
    # file_url is like /files/face_HR-EMP-001.jpg
    # or /private/files/face_HR-EMP-001.jpg
    if file_url.startswith("/files/"):
        return os.path.join(site_path, "public", file_url.lstrip("/"))
    elif file_url.startswith("/private/files/"):
        return os.path.join(site_path, "private", file_url.lstrip("/"))
    return None


@frappe.whitelist(allow_guest=False)
def recognize_and_checkin(image_base64: str, log_type: str = "IN"):
    """
    Called from browser JS.
    1. Takes webcam frame as base64
    2. Compares against all employee face images stored in Frappe
    3. If match found, creates Employee Checkin doc
    """
    # ── Convert incoming frame ──────────────────────────────────────
    frame = base64_to_cv2(image_base64)
    if frame is None:
        frappe.throw("Invalid image received")

    # Save incoming frame to a temp file (DeepFace needs file path)
    with tempfile.NamedTemporaryFile(suffix=".jpg", delete=False) as tmp:
        tmp_path = tmp.name
        cv2.imwrite(tmp_path, frame)

    try:
        # ── Anti spoofing check first ───────────────────────────────
        try:
            face_objs = DeepFace.extract_faces(
                img_path=tmp_path,
                anti_spoofing=True,
                enforce_detection=True
            )
            # If any face flagged as spoof
            for face in face_objs:
                if not face.get("is_real", True):
                    return {"status": "spoof", "message": "Spoof detected! Use your real face."}
        except ValueError as e:
            if "Spoof" in str(e):
                return {"status": "spoof", "message": "Spoof detected!"}
            # No face detected
            return {"status": "no_face", "message": "No face detected. Please look at camera."}

        # ── Compare against every employee face ─────────────────────
        employees = get_all_employee_faces()
        if not employees:
            return {"status": "error", "message": "No employee face images registered yet."}

        best_match     = None
        best_distance  = 999

        for emp in employees:
            emp_face_path = get_face_image_path(emp["face_image"])
            if not emp_face_path or not os.path.exists(emp_face_path):
                continue

            try:
                result = DeepFace.verify(
                    img1_path=tmp_path,
                    img2_path=emp_face_path,
                    model_name="ArcFace",
                    detector_backend="retinaface",
                    distance_metric="cosine",
                    enforce_detection=False,
                    silent=True
                )
                distance = result["distance"]
                if result["verified"] and distance < best_distance:
                    best_distance = distance
                    best_match    = emp

            except Exception:
                continue  # skip if DeepFace fails on this employee image

        # ── Create Employee Checkin if matched ──────────────────────
        if best_match:
            # Check for duplicate checkin in last 5 minutes
            recent = frappe.db.exists("Employee Checkin", {
                "employee": best_match["name"],
                "log_type": log_type,
                "time": [">=", frappe.utils.add_to_date(None, minutes=-5)]
            })
            if recent:
                return {
                    "status": "duplicate",
                    "message": f"{best_match['employee_name']} already checked {log_type} recently.",
                    "employee_name": best_match["employee_name"]
                }

            # Create checkin
            checkin = frappe.get_doc({
                "doctype":  "Employee Checkin",
                "employee": best_match["name"],
                "log_type": log_type,
                "time":     datetime.now(),
                "device_id": "Face Attendance Kiosk"
            })
            checkin.insert(ignore_permissions=True)
            frappe.db.commit()

            return {
                "status":        "success",
                "message":       f"Welcome, {best_match['employee_name']}! Checked {log_type}.",
                "employee_name": best_match["employee_name"],
                "employee_id":   best_match["name"],
                "time":          datetime.now().strftime("%H:%M:%S")
            }

        else:
            return {"status": "unknown", "message": "Face not recognized. Please contact HR."}

    finally:
        # Always clean up temp file
        if os.path.exists(tmp_path):
            os.remove(tmp_path)


@frappe.whitelist(allow_guest=False)
def save_employee_face(employee_id: str, image_base64: str):
    """
    Save a face image against an Employee record.
    Call this from employee profile to register face.
    """
    frame = base64_to_cv2(image_base64)
    if frame is None:
        frappe.throw("Invalid image")

    # Validate there's actually a face in the image
    try:
        DeepFace.extract_faces(
            img_path=frame,
            detector_backend="retinaface",
            enforce_detection=True
        )
    except ValueError:
        frappe.throw("No clear face detected. Please take a proper photo.")

    # Save as file attached to Employee
    filename = f"face_{employee_id}.jpg"
    _, buffer = cv2.imencode(".jpg", frame)
    img_bytes = buffer.tobytes()

    file_doc = frappe.get_doc({
        "doctype":        "File",
        "file_name":      filename,
        "attached_to_doctype": "Employee",
        "attached_to_name":    employee_id,
        "content":        img_bytes,
        "is_private":     1  # private so only server can access
    })
    file_doc.insert(ignore_permissions=True)

    # Store file URL on Employee doctype custom field
    frappe.db.set_value("Employee", employee_id, "face_image", file_doc.file_url)
    frappe.db.commit()

    return {"status": "success", "message": "Face registered successfully!"}