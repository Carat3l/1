def main():
    db_name = input().strip()
    global_init(db_name)
    session = create_session()

    users = session.query(User).filter(User.address == "module_1", User.age < 21).all()
    for user in users:
        user.address = "module_3"

    session.commit()


if __name__ == "__main__":
    main()
