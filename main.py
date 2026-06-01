def main() -> None:

    userDAO = UserDAO()

    userDAO.create_table()

    userDAO.insert_user(
        role="admin",
        email="admin@gmail.com",
        google_linked=True
    )

    print(userDAO.get_all_users())

    print(userDAO.get_by_email("admin@gmail.com"))

    eventDAO = EventDAO()

    eventDAO.create_table()

    eventDAO.insert_event(
        course_id=1,
        title="Cours Automatique",
        date_event="2026-05-23",
        start_time="08:00",
        end_time="10:00",
        salle="B12"
    )

    print(eventDAO.get_all_events())

    print(eventDAO.get_by_date("2026-05-23"))

    userDAO.close()
    eventDAO.close()


if __name__ == "__main__":
    main()
