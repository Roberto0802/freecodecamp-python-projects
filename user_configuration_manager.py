# 9. Create a dictionary named test_settings to store some configuration preferences
test_settings = {
    'theme': 'dark',
    'language': 'english'
}

# 1 & 2. Define add_setting function
def add_setting(settings_dict, key_value_tuple):
    key, value = key_value_tuple
    key = key.lower()
    value = value.lower()
    
    if key in settings_dict:
        return f"Setting '{key}' already exists! Cannot add a new setting with this name."
    
    settings_dict[key] = value
    return f"Setting '{key}' added with value '{value}' successfully!"

# 3 & 4. Define update_setting function
def update_setting(settings_dict, key_value_tuple):
    key, value = key_value_tuple
    key = key.lower()
    value = value.lower()
    
    if key not in settings_dict:
        return f"Setting '{key}' does not exist! Cannot update a non-existing setting."
    
    settings_dict[key] = value
    return f"Setting '{key}' updated to '{value}' successfully!"

# 5 & 6. Define delete_setting function
def delete_setting(settings_dict, key):
    key = key.lower()
    
    if key not in settings_dict:
        return "Setting not found!"
    
    del settings_dict[key]
    return f"Setting '{key}' deleted successfully!"

# 7 & 8. Define view_settings function
def view_settings(settings_dict):
    if not settings_dict:
        return "No settings available."
    
    output = "Current User Settings:\n"
    for key, value in settings_dict.items():
        output += f"{key.capitalize()}: {value}\n"
        
    return output
