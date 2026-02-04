from pyscript import document, display

def displayResult(event=None): # event is passed by the button click
    try:
        grade_val = document.getElementById("grade").value # str
        section = str(document.getElementById("section").value) # str
        
        if not grade_val or not section:
            display("⚠️ Please select both grade and section!", target="result")
            return
        
        grade = int(float(grade_val)) # Convert to int safely
        message = ""

        if grade == 7:
            if section == "Ruby":
                message = "You are in YELLOW TIGERS!"
            elif section == "Sapphire":
                message = "You are in RED BULLDOGS!"
            elif section == "Emerald":
                message = "You are in BLUE BEARS!"
            elif section == "Topaz":
                message = "You are in GREEN HORNETS!"

        elif grade == 8:
            if section == "Emerald":
                message = "You are in YELLOW TIGERS!"
            elif section == "Ruby":
                message = "You are in RED BULLDOGS!"
            elif section == "Topaz" or section == "Jade":
                message = "You are in BLUE BEARS!"
            elif section == "Sapphire":
                message = "You are in GREEN HORNETS!"

        elif grade == 9:
            if section == "Sapphire":
                message = "You are in YELLOW TIGERS!"
            elif section == "Topaz":
                message = "You are in RED BULLDOGS!"
            elif section == "Ruby":
                message = "You are in BLUE BEARS!"
            elif section == "Jade" or section == "Emerald":
                message = "You are in GREEN HORNETS!"

        elif grade == 10:
            if section == "Sapphire":
                message = "You are in YELLOW TIGERS!"
            elif section == "Emerald":
                message = "You are in RED BULLDOGS!"
            elif section == "Topaz":
                message = "You are in BLUE BEARS!"
            elif section == "Ruby":
                message = "You are in GREEN HORNETS!"

        elif grade == 11:
            if section == "Luna":
                message = "You are in YELLOW TIGERS!"
            elif section == "Amorsolo":
                message = "You are in GREEN HORNETS!"

        elif grade == 12:
            if section == "Tinio":
                message = "You are in RED BULLDOGS!"
            elif section == "Jose":
                message = "You are in BLUE BEARS!"

        if message: # If a message was set, display it
            display(message, target="result")
        else: # No matching team found
            display("No team found for this grade and section combination!", target="result")
    except Exception as ex: # Catch any unexpected errors
        display(f"Error: {str(ex)}", target="result")