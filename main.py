import sqlite3

connection = sqlite3.connect(
    "gym.db"
)

cursor = connection.cursor()

cursor.execute(
    """
    CREATE TABLE IF NOT EXISTS members(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        name TEXT,

        plan TEXT,

        fee INTEGER,

        status TEXT
    )
    """
)

connection.commit()

def get_text(message):

    while True:

        value = input(message).strip()

        if value == "":

            print(
                "\nValue cannot be empty"
            )

        else:

            return value


def get_number(message):

    while True:

        value = input(message).strip()

        try:

            value = int(value)

            if value < 0:

                print(
                    "\nValue cannot be negative"
                )

            else:

                return value

        except:

            print(
                "\nEnter numbers only"
            )
def add_member():

    name = get_text(
        "\nEnter member name: "
    )

    plan = get_text(
        "Enter membership plan: "
    )

    fee = get_number(
        "Enter membership fee: "
    )

    cursor.execute(
        """
        INSERT INTO members(
        name,
        plan,
        fee,
        status
        )
        VALUES (?,?,?,?)
        """,
        (
            name,
            plan,
            fee,
            "Active"
        )
    )

    connection.commit()

    print(
        "\nMember added"
    )

def view_members():

    cursor.execute(
        """
        SELECT *
        FROM members
        """
    )

    members = cursor.fetchall()

    print(
        "\nALL MEMBERS\n"
    )

    print(
        "ID | Name | Plan | Fee | Status"
    )

    for member in members:

        print(
            f"{member[0]} | {member[1]} | {member[2]} | {member[3]} | {member[4]}"
        )

while True:

    print(
        "\nGYM MEMBERSHIP MANAGEMENT SYSTEM"
    )

    print(
        "1 - Add Member"
    )

    print(
        "2 - View Members"
    )

    choice = input(
        "\nEnter choice: "
    )

    if choice == "1":

        add_member()

    elif choice == "2":

        view_members()

    else:

        print(
            "\nInvalid choice"
        )