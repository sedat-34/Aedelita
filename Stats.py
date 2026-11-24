max_stat = 15
starting_points = 5

stats = {"str":1 , "vit":1 , "int":1 , "agi":1}
points = 5

def allocate_points(stats,points):
    while points > 0:
        print("Your stats:")
        print("  strength:", stats["str"])
        print("  vitality:", stats["vit"])
        print("  intelligence:", stats["int"])
        print("  agility:", stats["agi"])
        print("Points left:", points)
        
        choice = input("Type str, vit, int OR agi: ").lower()
        if choice not in stats:
            print("That's not a valid stat. Try again")
            continue
        amount_text = input("How many points do you want to add: ")

        if not amount_text.isdigit():
            print("Type a whole number.")
            continue
        points = points - amount_text
        amount = int(amount_text)
        if amount <= 0 :
            print("Enter atleast 1 point.")
        elif amount > points:
            print("You don't have enough points for that. You only have", points)
        else:
            stats[choice] = stats[choice] + amount

    return stats

stats = allocate_points(stats, points)
print("All done. Your final stats are", stats)

#Have to get the points to change-got to test for all stats after making points decreaseable