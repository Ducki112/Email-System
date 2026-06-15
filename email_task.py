# --- OOP Email Simulator --- #

# --- Email Class --- #
# Create the class, constructor and methods to create a new Email object.
class Email:
    def __init__(self, email_address, subject_line, email_content):
        self.email_address = email_address
        self.subject_line = subject_line
        self.email_content = email_content
        self.has_been_read = False

    def mark_as_read(self):
        self.has_been_read = True


# Initialise the instance variables for each email.



# Create the 'mark_as_read()' method to change the 'has_been_read'
# instance variable for a specific object from False to True.



inbox = [] # Initialise an empty list outside the class to store the email objects.

# --- Functions --- #
# Build out the required functions for your program.



def populate_inbox():
    # Create 3 sample emails and add them to the inbox list.

    email1 = Email("bob@gmail.com", "Welcome to your inbox!", "Dear user, enjoy your stay!")
    email2 = Email("alice@yahoo.com", "Meeting Tomorrow", "Hi team, just confirming our meeting scheduled for tomorrow.")
    email3 = Email("charlie@outlook.com", "Project Update", "Here is the latest update on the project.")
    inbox.append(email1)
    inbox.append(email2)
    inbox.append(email3)
    # Added three sample emails to the inbox list. 



def list_emails():
    # Create a function that prints each email's subject line
    # alongside its corresponding index number,
    # regardless of whether the email has been read.
    for i, email in enumerate(inbox):
        print(f"{i}    {email.subject_line}")
    # This function simply prints each email's subject line with its corresponding index number at the same time.


def read_email(index):
    # Create a function that displays the email_address, subject_line,
    # and email_content attributes for the selected email.
    # After displaying these details, use the 'mark_as_read()' method
    # to set its 'has_been_read' instance variable to True.
    email = inbox[index]
    print(f"\nFrom: {email.email_address}")
    print(f"Subject: {email.subject_line}")
    print(f"Content: {email.email_content}")
    email.mark_as_read()
    print(f"\nEmail from {email.email_address} marked as read.\n")
    # This function takes an index as input, retrieves the corresponding email from the inbox list, and prints its details. It then marks the email as read using the 'mark_as_read()' method.


def view_unread_emails():
    # Create a function that displays all unread Email object subject lines
    # along with their corresponding index numbers.
    # The list of displayed emails should update as emails are read.
    unread = [(i, email) for i, email in enumerate(inbox) if not email.has_been_read]
    if unread:
        for i, email in unread:
            print(f"{i}   {email.subject_line}")
    else:
        print("No unread emails!")
    # This function creates a list of unread emails by checking the 'has_been_read' attribute of each email in the inbox. It then prints the subject lines and corresponding index numbers of the unread emails. If there are no unread emails, it prints a message indicating that there are none.   


# --- Lists --- #
# Initialise an empty list outside the class to store the email objects.

# --- Email Program --- #

# Call the function to populate the inbox for further use in your program.

# Fill in the logic for the various menu operations.

# Display the menu options for each iteration of the loop.
populate_inbox()


while True:
    user_choice = int(
        input(
            """\nWould you like to:
    1. Read an email
    2. View unread emails
    3. Quit application

    Enter selection: """
        )
    )

    if user_choice == 1:
        list_emails()
        index = int(input("Enter the index of the email you want to read: "))
        read_email(index)

    elif user_choice == 2:
        view_unread_emails()
        

    elif user_choice == 3:
        print("Goodbye!")
        break

    else:
        print("Oops - incorrect input.")