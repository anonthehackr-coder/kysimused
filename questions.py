questions = [
    {'q': 'Mis on Python?', 'opts': ['Madu', 'Programmeerimiskeel', 'Mõlemad', 'Mitte midagi'], 'ans': 'Programmeerimiskeel'},
    {'q': 'Pythoni faili laiend?', 'opts': ['.txt', '.py', '.exe', '.img'], 'ans': '.py'},
    {'q': 'Mis teeb print()?', 'opts': ['Näitab väljundit', 'Prindib paberile', 'Helistab emale', 'Lülitab arvuti välja'], 'ans': 'Näitab väljundit'},
    {'q': 'Pythoni kommentaari sümbol?', 'opts': ['//', '#', '/* */', '--'], 'ans': '#'},
    {'q': 'Mis on arv?', 'opts': ['"7"', '7', 'seitse', '"num"'], 'ans': '7'},
    {'q': 'Kood "Hi" näitamiseks?', 'opts': ['show("Hi")', 'print("Hi")', 'say("Hi")', 'echo("Hi")'], 'ans': 'print("Hi")'},
    {'q': 'Mis on nimekiri?', 'opts': ['[1,2,3]', '(1,2,3)', '{1,2,3}', '123'], 'ans': '[1,2,3]'},
    {'q': 'Pythoni lõi?', 'opts': ['Elon Musk', 'Guido van Rossum', 'Bill Gates', 'Ambani'], 'ans': 'Guido van Rossum'},
    {'q': 'Mis x = 5 määrab?', 'opts': ['String', 'Täisarv', 'Komakujutis', 'Loogiline'], 'ans': 'Täisarv'},
    {'q': "len('hello') väljund?", 'opts': ['4', '5', '6', 'h'], 'ans': '5'},
    {'q': 'if x == 5: print("Five") käivitub kui?', 'opts': ['x>5', 'x==5', 'x<5', 'Alati'], 'ans': 'x==5'},
    {'q': 'while x < 5: print(x); x +=1 kui x=2 prindib?', 'opts': ['2 3 4 5', '2 3 4', '1 2 3 4', '2 3'], 'ans': '2 3 4'},
    {'q': 'range(5) genereerib?', 'opts': ['0 kuni 4', '1 kuni 5', '0 kuni 5', '5 arvu'], 'ans': '0 kuni 4'},
    {'q': '[i**2 for i in range(5)]?', 'opts': ['[0,1,4,9,16]', '[0,1,2,3,4]', '[1,4,9,16,25]', '[0,2,4,6,8]'], 'ans': '[0,1,4,9,16]'},
    {'q': 'def func(): pass; func() tagastab?', 'opts': ['Viga', 'None', '0', "'None'"], 'ans': 'None'},
    {'q': 'list1 = [1,2,3]; list1.append(4); len(list1)?', 'opts': ['3', '4', '1 2 3 4', 'Viga'], 'ans': '4'},
    {'q': "{'a':1, 'b':2}['a']?", 'opts': ["'a'", '1', 'KeyError', '2'], 'ans': '1'},
    {'q': 'try: 1/0 except ZeroDivisionError: print("Error") prindib?', 'opts': ['Error', '0', 'Krahh', 'Midagi'], 'ans': 'Error'},
    {'q': "open('file.txt', 'r') kasutatakse?", 'opts': ['Kirjutamiseks', 'Lugemiseks', 'Lisamiseks', 'Kustutamiseks'], 'ans': 'Lugemiseks'},
    {'q': 'isinstance(5, int) tagastab?', 'opts': ['True', 'False', '5', 'TypeError'], 'ans': 'True'}
]


def logi_tulemus(fail, kysimus_nr, kasutaja_vast, oige_vast, tulemus):
    with open(fail, 'a', encoding='utf-8') as f:
        f.write(f"Küsimus {kysimus_nr}: {tulemus}\n")
        f.write(f"  Kasutaja: {kasutaja_vast}\n")
        f.write(f"  Õige: {oige_vast}\n\n")

print("🐍 PYTHONI KÜSIMUSTIK - 20 Küsimust 🐍")
print("=" * 60)
punktid = 0

open('oiged.txt', 'w', encoding='utf-8').close()
open('valed.txt', 'w', encoding='utf-8').close()

for i, kysm in enumerate(questions, 1):
    print(f"\n📝 Küsimus {i}/{len(questions)}: {kysm['q']}")
    for j, valik in enumerate(kysm['opts']):
        print(f"  {j+1}. {valik}")
    
    while True:
        try:
            valik = int(input("💡 Sinu vastus (1-4): ")) - 1
            if 0 <= valik < 4:
                break
            print("❌ Palun sisesta 1, 2, 3 või 4!")
        except ValueError:
            print("❌ Sisesta number 1-4!")
    
    kasutaja_vastus = kysm['opts'][valik]
    oige_vastus = kysm['ans']
    
    if kasutaja_vastus == oige_vastus:
        print("✅ ÕIGE!")
        punktid += 1
        logi_tulemus('oiged.txt', i, kasutaja_vastus, oige_vastus, 'ÕIGE')
    else:
        print(f"❌ VALE! Õige: {oige_vastus}")
        logi_tulemus('valed.txt', i, kasutaja_vastus, oige_vastus, 'VALE')

protsent = punktid / 20 * 100
print(f"\n🎯 LÕPP TULEMUS: {punktid}/20 ({protsent:.0f}%)")
print("\n📄 Tulemused salvestatud:")
print("   ✅ oiged.txt")
print("   ❌ valed.txt")
