stundenlohn = float(input("Dein gehalt pro stunde: "))
stunden_pro_tag = float(input("Deine stunden pro tag: "))
tag = stundenlohn * stunden_pro_tag
monat = tag * 20
year = monat * 12

print(f"Dein Stundenlohn beträgt {stundenlohn:.2f} €")
print(f"Du verdienst {tag:.2f} € pro Tag")
print(f"Du verdienst {monat:.2f} € im Monat")
print(f"Du verdienst {year:.2f} € im Jahr")

input("Beliebige Taste drücken um zu schließen...")
