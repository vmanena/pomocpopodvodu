# Pomoc po podvodu

[**pomocpopodvodu.cz**](https://pomocpopodvodu.cz/)

Web na podporu Veroniky, která se stala obětí telefonního podvodu (vishingu) a splácí jeho finanční následky. Cílem je pomoci jí se splácením půjček a zároveň šířit osvětu o kybernetických podvodech.

Za výzvou stojí [Václav Maněna](https://manena.info/).

## Obsah webu

- Veroničin příběh a informace o možnostech pomoci prostřednictvím transparentního účtu.
- QR kód pro platbu.
- Přehled milníků v sekci „Co už se povedlo“.
- Reportáž České televize a odkazy na preventivní materiály.

## Struktura projektu

| Soubor | Účel |
| --- | --- |
| `index.html` | Statická stránka včetně stylů |
| `nahled-srdce.jpg` | Náhledový obrázek |
| `qr-platba.png` | QR kód pro platbu |
| `reportaz-ct.jpg` | Náhled reportáže |
| `.github/workflows/deploy.yml` | Automatické nasazení |

## Aktualizace a nasazení

Web nevyžaduje sestavování ani instalaci závislostí. Nové milníky se přidávají chronologicky na konec sekce „Co už se povedlo“ v souboru `index.html`.

GitHub Actions automaticky nasazuje změny uvedených souborů webu a nasazovacího workflow z větve `main` na stávající hosting. Nasazení lze spustit také ručně v záložce Actions.

Před přenosem se kontroluje existence a neprázdnost všech čtyř souborů webu. Na hosting se nahrávají pouze tyto soubory; ostatní soubory na serveru se nemažou. Změny samotného README nasazení nespouštějí.

Přihlašovací údaje jsou uloženy v GitHub Actions Secrets:

- `FTP_SERVER`
- `FTP_USERNAME`
- `FTP_PASSWORD`

Kvůli kompatibilitě se stávajícím hostingem se používá nešifrované FTP. Pokud bude dostupný zabezpečený přenos, je vhodné na něj přejít.

## Podpora

Pomoci můžete příspěvkem na transparentní účet nebo sdílením webu. Aktuální informace najdete přímo na [pomocpopodvodu.cz](https://pomocpopodvodu.cz/).

**Žádná pomoc není malá. ❤️**
