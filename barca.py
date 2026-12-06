import csv
with open('laliga.csv', newline="",encoding="utf-8-sig")  as file:
    reader = csv.DictReader(file)
    count = 0
    for row in reader:
        print(f"{row['Date']}: {row['HomeTeam']} {row['FTHG']}-{row['FTAG']} {row['AwayTeam']}")
        count += 1
        if count == 5:
            break