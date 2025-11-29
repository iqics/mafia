import sqlite3


def insert_player(player_id, username):
    con = sqlite3.connect('db.db')
    cur = con.cursor()

    sql = f"INSERT INTO players (player_id, username) VALUES('{player_id}', '{username}')"
    cur.execute(sql)
    con.commit()
    con.close()


# insert_player(5, "Bob")


def players_amount():
    con = sqlite3.connect("db.db")
    cur = con.cursor()

    sql = f'SELECT * FROM players'
    cur.execut(sql)

    res = cur.fetchall()
    con.close()
    return len(res)

def get_mafia_usernames():
    con = sqlite3.connect("db.db")
    cur = con.cursor()

    sql = f"SELECT username FROM players WHERE role = 'mafia'"
    cur.execute(sql)
    res = cur.fetchall()
    names = ""
    for name in res:
        names += name[0] + "/n"
    con.close()
    return names

def get_players_roles():
    con = sqlite3.connect("db.db")
    cur = con.cursor()

    sql = f"SELECT player_id, role FROM"