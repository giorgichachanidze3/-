import random, math

rooms = {
    "forest": {"items": ["map", "sword"], "exits": ["cave", "river"]},
    "cave": {"items": ["key", "coin"], "exits": ["forest", "tower"]},
    "river": {"items": ["potion"], "exits": ["forest", "tower"]},
    "tower": {"items": ["sword", "key"], "exits": ["cave", "river", "treasure_room"]},
    "treasure_room": {"items": [], "exits": ["tower"]}
}
scores = {"key": 10, "map": 8, "sword": 7, "coin": 5, "potion": 6}

room, inv, score, energy, moves = "forest", [], 0, 100, 0

print("=== TREASURE HUNT ===  მიზანი: key + map + 20pt -> treasure_room")

while True:
    cmd = input(f"\n[{room} | E:{energy} S:{score} I:{len(inv)}] > ").split()
    if not cmd: continue
    c = cmd[0]

    if c == "quit":
        print("კარგად");
        break

    elif c == "status":
        print(f"ოთახი:{room}  energy:{energy}  score:{score}  inventory:{inv}")

    elif c == "inventory":
        print(f"ნივთები({len(inv)}): {inv if inv else 'ცარილია'}")

    elif c == "take":
        items = rooms[room]["items"]
        if not items:
            print("ნივთები არ არის.")
        else:
            it = cmd[1] if len(cmd) > 1 and cmd[1] in items else items[0]
            items.remove(it);
            inv.append(it);
            score += scores[it]
            print(f"აიღე: {it}  +{scores[it]}pt  | score={score}")

    elif c == "move" and len(cmd) > 1:
        dest = cmd[1]
        if dest not in rooms[room]["exits"]:
            print(f"გასასვლელები: {rooms[room]['exits']}")
        elif dest == "treasure_room" and not ("key" in inv and "map" in inv and score >= 20):
            print(f"საჭიროა: key={('key' in inv)} map={('map' in inv)} score>=20({score})")
        else:
            cost = random.randint(5, 15)
            energy -= cost;
            moves += 1;
            room = dest
            print(f"-> {room}  (-{cost} energy)")
            if moves % 3 == 0:
                bonus = math.ceil(score / 10)
                energy += bonus
                print(f"Bonus! +{bonus} energy")
            if energy <= 0:
                print("💀 energy ამოიწურა — წაიგე!");
                break
            print(f"ოთახში: {rooms[room]['items'] or 'ნივთები არ არის'}")
            if room == "treasure_room" and "key" in inv and "map" in inv and score >= 20 and len(inv) >= 3:
                print(f"🏆 გაიმარჯვე! score={score}  inv={inv}");
                break
    else:
        print("ბრძანებები: move <ოთახი>, take [ნივთი], inventory, status, quit")

