import datetime
import os
import requests
import config
def backup_otbi():
    # Get the current date and time for the backup folder name
    now = datetime.datetime.now()
    backup_folder = f"backups/backup_{now.strftime('%Y%m%d_%H%M%S')}"
    
    # Create the backup folder if it doesn't exist
    os.makedirs(backup_folder, exist_ok=True)
    
    file_name = (f"{backup_folder}/" f"OTBI_Backup_{now}.catalog")
    print("Connected to OTBI")
    # Set up the session and login to OTBI
    response = requests.get(config.OTBI_URL, auth=(config.USERNAME, config.PASSWORD))
    
    

    if response.status_code == 200:
        print("Login successful.")
        with open(file_name, 'wb') as file:
            file.write(response.content)
        print(f"Backup saved to {file_name}")
    else:
        print(f"Login failed with status code: {response.status_code}")
    
if __name__ == "__main__":
    backup_otbi()

