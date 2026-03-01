from pyscript import display, document

#Page 1     Took 2 hours
def make_acc(e):
    document.getElementById('output').innerHTML = ""

    username = document.getElementById("username").value    #To get the username entered and length
    user_len = len(username)

    password = document.getElementById("password").value    #To get the password entered and length
    pass_len = len(password)

    letter_check = False    #Code that always loops to check if the password entered has a digit and a letter
    number_check = False
    for req in password:
        if req.isalpha():
            letter_check = True
        if req.isdigit():
            number_check = True

    #Code to check everything, give unique dialogue in each different situation, and tells what's wrong/missing
    if not user_len < 7:
        if not pass_len < 10:
            if letter_check == True:
                if number_check == True:
                    display("Account Successfully Created!", target="output", append=False)
                else:
                    display(f"""The Password needs to contain at least one number\nAccount Creation Denied""", target="output", append=False)
            elif letter_check == False and number_check == False:
                display(f"""The Password needs to contain at least one letter and one number\nAccount Creation Denied""", target="output", append=False)
            else:
                display(f"""The Password needs to contain at least one letter\nAccount Creation Denied""", target="output", append=False)
        else:
            if letter_check == False or number_check == False:
                display(f"""The Password needs to contain at least 10 digits\none letter, and one number\nAccount Creation Denied""", target="output", append=False)
            else:
                display(f"""The Password needs to contain at least 10 digits\nAccount Creation Denied""", target="output", append=False)


    elif not pass_len < 10:
        if letter_check == True:
            if number_check == True:
                display(f"""The username must contain at least 7 digits\nPassword is all good though\nAccount Creation Denied""", target="output", append=False)
            else:
                display(f"""The username must contain at least 7 digits\nPassword should also contain at least one number\nAccount Creation Denied""", target="output", append=False)
        elif letter_check == False and number_check == False:
            display(f"""The username must contain at least 7 digits\nPassword should also contain\nat least one number and letter\nAccount Creation Denied""", target="output", append=False)
        else:
            display(f"""The username must contain at least 7 digits\nPassword should also contain\nat least on letter\nAccount Creation Denied""", target="output", append=False)
    else:
        if letter_check == False or number_check == False:
            display(f"""The username must contain at least 7 digits\nPassword should also contain\nat least 10 digits, one letter, and one number\nAccount Creation Denied""", target="output", append=False)
        else:
            display(f"""The username must contain at least 7 digits\nPassword should also contain\nat least 10 digits\nAccount Creation Denied""", target="output", append=False)





#Page 2     Took 3 days
def sign_up(e): #All of these get the values needed for the next code/to check if they can participate in Intramurals and tells the teams
    reg_selected = document.querySelector('input[name="registration"]:checked')
    clear_selected = document.querySelector('input[name="clearance"]:checked')

    registration = reg_selected.value if reg_selected else None       #to check if the checkboxes are checked Part 1
    clearance = clear_selected.value if clear_selected else None

    grade_level = int(document.getElementById("level").value)
    section = int(document.getElementById('section').value)

    if registration == "yes" and clearance == "yes":                  #to check if the checkboxes are checked Part 2 - THis will make it so if the checkboxes aren't checked, or one of them isn't checked, it won't do the code for now, so it won't cause an error
        check = ("checked")
    elif registration == "no" and clearance == "no":
        check = ("checked")
    elif registration == "yes" or clearance == "yes":
        if registration == "no" or clearance == "no":
            check = ("checked")
        else:
            check = ("unchecked")
    else:
        check = ("unchecked")

    if check == "checked":
        if registration == "yes": #First checks if registration is picked yes, as it's the most vital info
            if clearance == "yes": #Secondly, checks if the student has gotten their clearance letter, leading to the next set of codes
                if section == 1: #Runs the code when Emerald is picked whilst also checking if they're in the grades 7-10 and then tells their Intramurals team
                    if grade_level >= 1 and grade_level <= 4:
                        display("Congratulations! You are part of the Red Bulldogs!⋆🐾°", target="output", append=False)
                    else:
                        display("Only Grades 7-10 are eligible for Intramurals, sorry.", target="output", append=False)
                elif section == 2: #Runs the code when Topaz is picked whilst also checking if they're in the grades 7-10 and then tells their Intramurals team
                    if grade_level >= 1 and grade_level <= 4:
                        display("Congratulations! You are part of the Blue Bears!🧸ིྀ ⊹ ࣪ ˖", target="output", append=False)
                    else:
                        display("Only Grades 7-10 are eligible for Intramurals, sorry.", target="output", append=False)
                elif section == 3: #Runs the code when Ruby is picked whilst also checking if they're in the grades 7-10 and then tells their Intramurals team
                    if grade_level >= 1 and grade_level <= 4:
                        display("Congratulations! You are part of the Green Hornets!🐝₊˚⊹｡.", target="output", append=False)
                    else:
                        display("Only Grades 7-10 are eligible for Intramurals, sorry.", target="output", append=False)
                elif section == 4: #Runs the code when Sapphire is picked whilst also checking if they're in the grades 7-10 and then tells their Intramurals team
                    if grade_level >= 1 and grade_level <= 4:
                        display("Congratulations! You are part of the Yellow Tigers!₍⸍⸌̣ʷ̣̫⸍̣⸌₎₍⸍⸌̣ʷ̣̫⸍̣⸌₎", target="output", append=False)
                    else:
                        display("Only Grades 7-10 are eligible for Intramurals, sorry.", target="output", append=False)
                elif section == 5: #Runs the code when Jade is picked whilst also checking if they're in the grades 7-10 and then tells their Intramurals team
                    if grade_level >= 1 and grade_level <= 4:
                        display("Congratulations! You are part of the Blue Bears!🧸ིྀ ⊹ ࣪ ˖", target="output", append=False)
                    else:
                        display("Only Grades 7-10 are eligible for Intramurals, sorry.", target="output", append=False)
            else:
                display("Please get your clearance letter, and you're all set!", target="output", append=False)
        else:
            display("First of all, please register before anything to participate in Intramurals, thank you.", target="output", append=False)
    elif check == "unchecked": #The part of the check code that gets rid of the error ✨
        display("Please answer the checkboxes before anything, thank you.", target="output", append=False)
        pass





#Page 3         Took 2 hours
def list_players(e):
    document.getElementById('output').innerHTML = ""

    team = int(document.getElementById('team_selected').value)

    if team == 1: #Red Bulldogs|Real Names
        red_names = ["Adrian Gavina","Alexander Joel Janayan","Alexandra Vargas",
                     "Arabella Lubo","Audrey Tan","Cyrene Brion",
                     "Emille Barcelona","Fateh Singh","Gavin Francisco",
                     "Gianna Entrada","Ioana Biel B. Haberia","Jabez Libutan",
                     "Jairo James Agudo","Janine Mariposque","Karla Cassandra Del Prado",
                     "Lian Candice Castro","Lucas Reyes","Luisa Manuel",
                     "Matthew Banaag","Miguel Buo","Mikko Alaiza",
                     "Naser A Al Hazmi","Rycob Pagtalunan","Shia Adam Jayzen Cruz",
                     "Sofia Guevarra","Tyronne Jaiho Subaan","Xylee Goyenechea",
                     "Zaldivar James Guile"]
        #Loop to display everything inside the List
        for name_red in red_names:
            display(name_red, target="output")

    elif team == 2: #Blue Bears|Fake Names
        blue_names = ["Emmanuel Mahoney","Nicole Proctor","Ibrahim Nash",
                      "Beatrice Todd","Zachery Small","Eoin Castillo",
                      "Rex Turner","Imran Wolf","Bethan Banks",
                      "Solomon Herman","Khalid Riggs","Talia Odling",
                      "Blanche Winter","Lily Owens","Dafydd Gamble",
                      "Reuben Kent","Shayla Mccarthy","Bruce Whitaker",
                      "Bryn Ortiz","Izaak Montes","Hassan Erickson",
                      "Cleo Little","Nevaeh Fuentes","Bricky Wall",
                      "Henry Jackson","Maxwell Valenzuela","Theo Falicia",
                      "Inaya Barrera"]
        #Loop to display everything inside the List
        for name_blue in blue_names:
            display(name_blue, target="output")
            
    elif team == 3: #Green Hornets|Fake Names
        green_names = ["Agnes Salinas","Sami Goodwin","Stanley Gill",
                       "Abubakar Gallagher","Jamie Flores","Ashley Henderson",
                       "Ernest Schultz","Lukas Aguilar","Pablo Mckenzie",
                       "Libbie Mahoney","Norman Nielsen","Kyran Lester",
                       "Albie Whitaker","Shaun Robert Murphy","Austin Bean",
                       "Malcom Todd","Tina Barlow","Aoife Velez",
                       "Darren O'Reillyn","Everly Lozada","Fintan Sanford",
                       "Bruno Saturn","Bea Tubee","Ewan Korn",
                       "Habibi Ibarra","Annabel Boyer","Jimmy Roberts",
                       "Dim Witt","Mami Onii","James Tyler"]
        #Loop to display everything inside the List
        for name_green in green_names:
            display(name_green, target="output")
            
    elif team == 4: #Yellow Tigers|Fake Names
        yellow_names = ["Asim Joyce","Emo Holloway","Levi Walker",
                       "Yousef Southerland","Shirley Johns","Oliver Mcclame",
                       "Lois Griffin","Ayden Cantut' Jr.","Alexander Sham",
                       "Conrad Poni","Kaitlyn Hilton","Zayd Morales",
                       "Zahara Mayer","Tristan Collins","Adrian Kirby III",
                       "Brooklyn Pinta","Rachael Mcguire","Erin Chang",
                       "Robin Padilla","Iestyn Walter","Philippa Hammond",
                       "Leav' Fey","Jenna Ortega","Lon Wolf",
                       "Donovan Larson","Ernest Savage Jr.","Lacey Brines",
                       "Birdie Gims","Clark Kent"]
        #Loop to display everything inside the List
        for name_yellow in yellow_names:
            display(name_yellow, target="output")

    else:
        pass