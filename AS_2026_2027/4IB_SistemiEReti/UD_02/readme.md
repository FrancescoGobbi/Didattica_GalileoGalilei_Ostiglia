### Unità Didattica 02 — Subnetting a maschera variabile (VLSM)

**Classe 4IB · Sistemi e Reti · Anno scolastico 2026/2027**

L’unità parte dai limiti del subnetting FLSM e mostra come il VLSM assegna a ogni sotto-rete un blocco adatto al numero di host, costruendo il piano di indirizzamento una sotto-rete alla volta. Nella seconda lezione si passa a più LAN collegate tra loro in una rete MAN, dove anche i link tra i router entrano nel piano.

Argomenti dell’unità:

- [X] Limiti del FLSM: indirizzi sprecati e domande di progetto prima di scegliere le maschere.
- [X] Tecnica VLSM: ordinare le sotto-reti, calcolare h, prefisso e s, scegliere la s di ogni rete.
- [X] Piano di indirizzamento VLSM, default gateway delle interfacce del router e inoltro con la messa in AND.
- [X] Controlli finali ed errori frequenti: ordine sbagliato, spazio esaurito, sovrapposizione dei blocchi.
- [ ] Reti LAN, MAN e WAN; ruolo del router e dei link punto-punto.
- [ ] Indirizzi dei link: blocco /30 e piano VLSM con LAN e link.
- [ ] Next hop, forwarding table dei router e percorso di un pacchetto tra due sedi.

Materiale disponibile:

- **[4IB_SistemiEReti_UD02_L01.pdf](4IB_SistemiEReti_UD02_L01.pdf)**: dal FLSM al VLSM; indirizzi sprecati nel FLSM, le quattro domande di progetto e la tecnica VLSM. Esempio guidato su 172.16.8.0/24 in sei fasi, piano di indirizzamento, schema con gateway e PC, inoltro di un pacchetto verso N3; secondo esempio, sintesi del procedimento, esercizi con soluzioni.
- **[4IB_SistemiEReti_UD02_L02.pdf](4IB_SistemiEReti_UD02_L02.pdf)**: come si collegano le LAN di tre sedi in una rete MAN, dal piano di indirizzamento con i link fino alle forwarding table dei router, con esercizi e soluzioni.
