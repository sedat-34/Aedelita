max_stat = 10
starting_points = 5

def allocate_points(stats,points):
    while points > 0:
        print("Your stats:")
        print("  Strength:", stats["str"])
        print("  Vitality:", stats["vit"])
        print("  Intelligence:", stats["int"])
        print("  Agility:", stats["agi"])
        print("Points left:", points)
        print("Maximum points per stat:", max_stat)
        
        choice = input("Type str, vit, int OR agi: ").lower()
        if choice not in stats:
            print("That's not a valid stat. Try again")
            continue
        amount_text = input("How many points would you like to invest on this stat: ")

        if not amount_text.isdigit():
            print("Type a whole number.")
            continue

        amount = int(amount_text)

        if amount <= 0 :
            print("Enter atleast 1 point.")
            continue
        elif amount > points:
            print("You don't have enough points for that. You only have", points)
            continue
        elif amount + stats[choice] > max_stat:
            print("That surpasses the amount of points you can allocate.")
            continue
        else:
            stats[choice] = stats[choice] + amount
            points -= amount

    return stats

