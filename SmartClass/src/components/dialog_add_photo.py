import streamlit as st
from src.database.db import enroll_student_to_subject
from src.database.config import supabase
from PIL import Image
import time

@st.dialog("Capture or upload photos")
def add_photos_dialog():
    st.write('Add classroom photos to scan for attendance')

    # Ensure your target list exists in session state so it doesn't crash
    if 'attendance_images' not in st.session_state:
        st.session_state.attendance_images = []

    if 'photo_tab' not in st.session_state:
        st.session_state.photo_tab = 'camera'

    t1, t2 = st.columns(2)

    with t1:
        # FIX 1: Changed 'tertiary' to 'secondary'
        type_camera = "primary" if st.session_state.photo_tab == 'camera' else 'secondary'
        # FIX 2: Replaced width='stretch' with use_container_width=True
        if st.button('Camera', type=type_camera, use_container_width=True):
            st.session_state.photo_tab = 'camera'
            st.rerun()

    with t2:
        # FIX 1: Changed 'tertiary' to 'secondary'
        type_upload = "primary" if st.session_state.photo_tab == 'upload' else 'secondary'
        # FIX 2: Replaced width='stretch' with use_container_width=True
        if st.button('Upload photos', type=type_upload, use_container_width=True):
            st.session_state.photo_tab = 'upload'
            st.rerun()

    if st.session_state.photo_tab == 'camera':
        cam_photo = st.camera_input('Take Snapshot', key='dialog_cam')
        if cam_photo:
            st.session_state.attendance_images.append(Image.open(cam_photo))
            st.toast('Photo Captured')
            time.sleep(0.5) # Small pause for the user experience
            st.rerun()

    if st.session_state.photo_tab == 'upload':
        uploaded_files = st.file_uploader('Choose image files', type=['jpg', 'png', 'jpeg'], accept_multiple_files=True, key='dialog_upload')

        # FIX 3: We check if images were added, but we don't clear/rerun immediately 
        # to avoid duplicating items on every native page re-render.
        if uploaded_files:
            new_images = [Image.open(f) for f in uploaded_files]
            # Simple deduplication check or direct append assignment
            st.session_state.attendance_images = new_images
            st.success(f"{len(uploaded_files)} photo(s) staged successfully!")

    st.divider()
    # Shows the count of currently staged images
    st.caption(f"Currently staged images: {len(st.session_state.attendance_images)}")
    
    # FIX 2: Replaced width='stretch' with use_container_width=True
    if st.button('Done', type='primary', use_container_width=True):
        st.rerun()