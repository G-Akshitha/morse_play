import os
import shutil
import gc
import stat

# Base Folder
BASE_FOLDER = "profiles"
os.makedirs(BASE_FOLDER, exist_ok=True)


# Get All Profiles
def get_profiles():
    """
    Returns a sorted list of all profile names.
    """
    profiles = []

    for folder in os.listdir(BASE_FOLDER):
        folder_path = os.path.join(BASE_FOLDER, folder)
        if os.path.isdir(folder_path):
            profiles.append(folder)

    profiles.sort()
    return profiles


# Check if Profile Exists
def profile_exists(profile_name):
    return os.path.exists(os.path.join(BASE_FOLDER, profile_name))


# Create Profile
def create_profile(profile_name):
    """
    Creates a new user profile.
    """
    user_folder = os.path.join(BASE_FOLDER, profile_name)
    os.makedirs(user_folder, exist_ok=True)
    return user_folder

def remove_readonly(func, path, excinfo):
    """
    Error handler for shutil.rmtree to clear read-only permissions if Windows locks a file.
    """
    try:
        os.chmod(path, stat.S_IWRITE)
        func(path)
    except Exception as e:
        print(f"Failed to clear permission for {path}: {e}")

# Delete Profile
def delete_profile(profile_name):
    # Deletes the entire user profile.  
    folder = os.path.join(BASE_FOLDER, profile_name)
    
    if not os.path.exists(folder):
        return False

    try:
        # Force garbage collection to release any unclosed file handles held by Streamlit
        gc.collect()

        # Attempt recursive delete with permission fallback
        shutil.rmtree(folder, onerror=remove_readonly)
        
        # Double check if folder was completely removed
        return not os.path.exists(folder)
    
    except Exception as e:
        print("Delete Error:", e)
        import traceback
        traceback.print_exc()
        return False
    
# Get User Folder
def get_user_folder(profile_name):
    return os.path.join(BASE_FOLDER, profile_name)


# Get Reports Folder
def get_reports_folder(profile_name):
    """
    Reports are stored directly inside the user's folder.
    """
    return os.path.join(BASE_FOLDER, profile_name)


# Get Next Session Number
def get_next_session(profile_name):
    reports_folder = get_reports_folder(profile_name)

    if not os.path.exists(reports_folder):
        return 1

    reports = [
        file for file in os.listdir(reports_folder)
        if file.endswith(".json")
    ]

    return len(reports) + 1