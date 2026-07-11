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

def gym_summary():

    print("\nGYM SUMMARY\n")

    cursor.execute(
        """
        SELECT fee, status
        FROM members
        """
    )

    rows = cursor.fetchall()

    if len(rows) == 0:

        print(
            "No members found"
        )

        return

    active = 0
    inactive = 0
    total_fee = 0

    for row in rows:

        total_fee += row[0]

        if row[1] == "Active":

            active += 1

        else:

            inactive += 1

    print(
        f"Total Members: {len(rows)}"
    )

    print(
        f"Active Members: {active}"
    )

    print(
        f"Inactive Members: {inactive}"
    )

    print(
        f"Total Membership Fee: {total_fee}"
    )

def search_member():

    member = get_text(
        "\nEnter member name: "
    )

    cursor.execute(
        """
        SELECT *
        FROM members
        WHERE TRIM(LOWER(name)) = TRIM(LOWER(?))
        """,
        (
            member,
        )
    )

    result = cursor.fetchone()

    if result:

        print(
            f"\n{result[1]} | {result[2]} | Fee: {result[3]} | {result[4]}"
        )

    else:

        print(
            "\nMember not found"
        )

def delete_member():

    member = get_text(
        "\nEnter member name: "
    )

    cursor.execute(
        """
        DELETE FROM members
        WHERE TRIM(LOWER(name)) = TRIM(LOWER(?))
        """,
        (
            member,
        )
    )

    connection.commit()

    if cursor.rowcount > 0:

        print(
            "\nMember deleted"
        )

    else:

        print(
            "\nMember not found"
        )

def renew_membership():

    member = get_text(
        "\nEnter member name: "
    )

    cursor.execute(
        """
        SELECT *
        FROM members
        WHERE TRIM(LOWER(name)) = TRIM(LOWER(?))
        """,
        (
            member,
        )
    )

    result = cursor.fetchone()

    if result is None:

        print(
            "\nMember not found"
        )

        return

    fee = get_number(
        "Enter new membership fee: "
    )

    cursor.execute(
        """
        UPDATE members
        SET fee = ?,
            status = ?
        WHERE TRIM(LOWER(name)) = TRIM(LOWER(?))
        """,
        (
            fee,
            "Active",
            member
        )
    )

    connection.commit()

    print(
        "\nMembership renewed"
    )

def active_members():

    print("\nACTIVE MEMBERS\n")

    cursor.execute(
        """
        SELECT
        name,
        plan
        FROM members
        WHERE status = 'Active'
        """
    )

    members = cursor.fetchall()

    if len(members) == 0:

        print(
            "No active members"
        )

        return

    print(
        "Name | Plan"
    )

    for member in members:

        print(
            f"{member[0]} | {member[1]}"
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

    print(
        "3 - Gym Summary"
    )

    print(
        "4 - Search Member"
    )

    print(
        "5 - Delete Member"
    )

    print(
        "6 - Renew Membership"
    )

    print(
        "7 - Active Members Report"
    )

    print(
        "8 - Exit"
    )

    choice = input(
        "\nEnter choice: "
    )

    if choice == "1":

        add_member()

    elif choice == "2":

        view_members()

    elif choice == "3":

        gym_summary()

    elif choice == "4":

        search_member()
    
    elif choice == "5":

        delete_member()

    elif choice == "6":

        renew_membership()
    
    elif choice == "7":

        active_members()

    elif choice == "8":
          
       print(
        "\nGoodbye"
       )

       break
    
    else:

        print(
            "\nInvalid choice"
        )