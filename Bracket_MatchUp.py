#PP3

def main():
    numbers = []
    round = 0
    bm = 0

    count = int(input("Enter the Number of Contestant: "))

    for x in range(count):
        user = input(f"Enter Contestant # {x+1}: ")
        numbers.append(int(user))

    while len(numbers) > 1:
        winners = []

        while len(numbers) > 1: #battle until there are still contestants
                                #save winners too 'winners[]'
            round += 1
            bm += 1

            P1 = numbers[0]
            P2 = numbers[-1]

            if P1 > P2:
                winner = P1
                loser = P2
            else:
                winner = P2
                loser = P1

            print(f"Round {round}: {P1} vs {P2} Winner is: {winner}")

            winners.append(winner)

            numbers.pop(0)
            numbers.pop(-1)


        if len(numbers) == 1: #not enough contestants for battle (default winner)
            round += 1
            print(f"Round {round}: Default Winner is: {numbers[0]}")
            print(f"Next ...")
            winners.append(numbers[0])
            numbers.pop(0)

        numbers = winners #after a bracket match,
                          #save the winners[] into numbers[]

    print(f"Champion: {numbers[0]}")
    print(f"Total Bracket Matches: {bm}")
    print(f"Total Rounds: {round}")

if __name__ == "__main__":
    main()