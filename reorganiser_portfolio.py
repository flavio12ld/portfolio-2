from pathlib import Path
import re, shutil

ROOT = Path(__file__).resolve().parent

def read(name):
    p = ROOT / name
    if not p.exists():
        raise FileNotFoundError(name)
    return p.read_text(encoding="utf-8-sig")

def save(name, content):
    p = ROOT / name
    backup = p.with_suffix(p.suffix + ".bak")
    if p.exists() and not backup.exists():
        shutil.copy2(p, backup)
    p.write_text(content, encoding="utf-8")
    print("Mis à jour :", name)

hub = read("projet.html")
school = read("projet-scolaire.html")

cards = r'''        <section class="section" style="padding-top:20px">
            <div class="container grid cols-2">
                <a href="projet-universitaire.html" class="card card-hover hub-card reveal">
                    <div class="ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M2 9l10-5 10 5-10 5L2 9z"/><path d="M6 11v5c0 1.5 3 3 6 3s6-1.5 6-3v-5"/></svg></div>
                    <span class="badge" style="align-self:flex-start;margin-bottom:12px">BUT R&amp;T · 3e année</span>
                    <h2>Projets universitaires</h2>
                    <p>Mes projets en cybersécurité : audit, mini-SOC, SAE 501 et sécurisation d'infrastructures réseau.</p>
                    <span class="more">Voir les projets →</span>
                </a>
                <a href="projet-scolaire.html" class="card card-hover hub-card reveal d1">
                    <div class="ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/></svg></div>
                    <span class="badge" style="align-self:flex-start;margin-bottom:12px">BTS SIO SISR</span>
                    <h2>Projets scolaires</h2>
                    <p>Infrastructure réseau sécurisée GSB, site vitrine, portfolio et autres réalisations de BTS.</p>
                    <span class="more">Voir les projets →</span>
                </a>
                <a href="projet-entreprise.html" class="card card-hover hub-card reveal">
                    <div class="ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2M3 13h18"/></svg></div>
                    <span class="badge cyan" style="align-self:flex-start;margin-bottom:12px">Stage · 2025</span>
                    <h2>FORVIA Clean Mobility</h2>
                    <p>Amélioration de DORY, application interne de gestion des inventaires et configurations.</p>
                    <span class="more">Voir le stage →</span>
                </a>
                <a href="projet-entreprise-2.html" class="card card-hover hub-card reveal d1">
                    <div class="ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6l8-3z"/><path d="M9 12l2 2 4-4"/></svg></div>
                    <span class="badge cyan" style="align-self:flex-start;margin-bottom:12px">Stage · 2026</span>
                    <h2>Stellantis</h2>
                    <p>Automatisation des audits CIS-CAT, hardening et découverte de NeuVector.</p>
                    <span class="more">Voir le stage →</span>
                </a>
            </div>
        </section>'''

hub, count = re.subn(r'        <section class="section" style="padding-top:20px">[\s\S]*?        </section>', lambda m: cards, hub, count=1)
if count != 1:
    raise RuntimeError("Grille de cartes introuvable dans projet.html")

# La page BTS conserve ses sections GSB et autres réalisations.
bts, count = re.subn(r'        <!-- OBJECTIFS 3E ANNÉE -->[\s\S]*?        <!-- GSB -->', '        <!-- PROJETS BTS SIO -->', school, count=1)
if count != 1:
    raise RuntimeError("Section BUT introuvable dans projet-scolaire.html")
bts = bts.replace("<title>Projets scolaires — Flavio Lodé</title>", "<title>Projets BTS SIO — Flavio Lodé</title>")
bts = bts.replace('content="Du BTS SIO au BUT R&T : infrastructure réseau sécurisée GSB, projets web et objectifs en cybersécurité."', 'content="Projets réalisés en BTS SIO SISR : infrastructure réseau sécurisée GSB et réalisations web."')
bts = bts.replace('<span class="eyebrow reveal">Projets scolaires</span>', '<span class="eyebrow reveal">BTS SIO SISR</span>')
bts = bts.replace('<h1 class="reveal d1">Mon parcours, <span class="grad">mes projets</span></h1>', '<h1 class="reveal d1">Mes projets de <span class="grad">BTS SIO</span></h1>')
bts = bts.replace('<p class="lead reveal d2">Du BTS SIO au BUT Réseaux et Télécommunications, découvrez les projets qui construisent mon parcours.</p>', '<p class="lead reveal d2">Mes réalisations en BTS SIO option SISR : infrastructure, administration systèmes et réseaux et développement web.</p>')

# La page universitaire reprend le header/footer du site existant.
start = school.index('    <main id="contenu">')
end = school.index('    <footer class="site-footer">')
head = school[:start]
foot = school[end:]
head = head.replace("<title>Projets scolaires — Flavio Lodé</title>", "<title>Projets universitaires — Flavio Lodé</title>")
head = head.replace('content="Du BTS SIO au BUT R&T : infrastructure réseau sécurisée GSB, projets web et objectifs en cybersécurité."', 'content="Projets universitaires en BUT Réseaux et Télécommunications, parcours cybersécurité."')

main = r'''    <main id="contenu">
        <section class="page-hero">
            <div class="container">
                <a href="projet.html" class="back-link reveal">← cd ../projets</a>
                <br>
                <span class="eyebrow reveal">BUT R&amp;T · 3e année</span>
                <h1 class="reveal d1">Mes objectifs en <span class="grad">cybersécurité</span></h1>
                <p class="lead reveal d2">Les projets et mises en situation qui accompagnent mon parcours cybersécurité en Réseaux &amp; Télécommunications.</p>
            </div>
        </section>
        <section class="section" style="padding-top:20px">
            <div class="container">
                <div class="section-head reveal">
                    <div><span class="num">// 3e année BUT R&amp;T</span><h2>Mes objectifs en cybersécurité</h2></div>
                </div>
                <div class="split">
                    <div class="card intro-panel reveal">
                        <span class="badge cyan">Prochaine étape</span>
                        <h3>BUT Réseaux et Télécommunications</h3>
                        <p>Ces projets accompagnent ma 3e année, parcours cybersécurité. Ils me permettent d'approfondir l'audit, la détection et la sécurisation des infrastructures dans des environnements réseau réalistes.</p>
                        <ul class="list-arrow"><li>Analyser les risques</li><li>Détecter les menaces</li><li>Protéger les infrastructures</li></ul>
                    </div>
                    <div class="grid cols-2">
                        <article class="card card-hover proj-card reveal">
                            <div class="top"><span class="index-num">01</span><span class="badge cyan">À venir</span></div>
                            <h3>Audit de sécurité et test d'intrusion</h3>
                            <p>Évaluer la sécurité d'un système d'information, rechercher ses vulnérabilités et proposer des recommandations adaptées.</p>
                            <div class="tags"><span class="tag">Kali Linux</span><span class="tag">Nmap</span><span class="tag">Metasploit</span><span class="tag">OWASP</span></div>
                            <div class="deliverable"><b>Livrables</b>Rapport d'audit, cartographie des vulnérabilités et plan de remédiation.</div>
                        </article>
                        <article class="card card-hover proj-card reveal d1">
                            <div class="top"><span class="index-num">02</span><span class="badge cyan">À venir</span></div>
                            <h3>Mise en place d'un mini-SOC</h3>
                            <p>Centraliser les journaux, détecter les comportements suspects et suivre les alertes de sécurité d'une infrastructure réseau.</p>
                            <div class="tags"><span class="tag">SIEM</span><span class="tag">Wazuh</span><span class="tag">ELK</span><span class="tag">Linux</span></div>
                            <div class="deliverable"><b>Livrables</b>Règles de détection, collecte des logs et tableau de bord de supervision.</div>
                        </article>
                        <article class="card card-hover proj-card reveal">
                            <div class="top"><span class="index-num">03</span><span class="badge">En cours</span></div>
                            <h3>SAE 501 – Conception et déploiement d'une infrastructure réseau</h3>
                            <p>Déployer sous VMware ESXi une infrastructure d'entreprise virtualisée comprenant plusieurs VLAN, des services DNS et Active Directory, du routage, du filtrage réseau et une zone DMZ.</p>
                            <div class="tags"><span class="tag">VMware ESXi</span><span class="tag">Debian 13</span><span class="tag">BIND9 / DNSSEC</span><span class="tag">Windows Server</span><span class="tag">Cisco CSR1000v</span><span class="tag">BGP</span><span class="tag">NAT</span><span class="tag">iSCSI</span></div>
                            <div class="deliverable"><b>Mon périmètre</b>Configuration DNS et autorité de certification, routage WAN, NAT et filtrage, services VLAN et participation aux services d'infrastructure.</div>
                        </article>
                        <article class="card card-hover proj-card reveal d1">
                            <div class="top"><span class="index-num">04</span><span class="badge cyan">À venir</span></div>
                            <h3>Sécurisation d'une infrastructure réseau</h3>
                            <p>Concevoir une architecture résiliente intégrant le cloisonnement, le contrôle des accès, le chiffrement et le durcissement des équipements.</p>
                            <div class="tags"><span class="tag">VLAN</span><span class="tag">Firewall</span><span class="tag">VPN</span><span class="tag">802.1X</span></div>
                            <div class="deliverable"><b>Livrables</b>Architecture documentée, politique de filtrage et tests de sécurité.</div>
                        </article>
                    </div>
                </div>
            </div>
        </section>
    </main>

'''
university = head + main + foot

assert "SAE 501" in university and "Réponse à incident et forensique" not in university
assert "Infrastructure réseau sécurisée GSB" in bts and "SAE 501" not in bts
assert "projet-universitaire.html" in hub

save("projet.html", hub)
save("projet-scolaire.html", bts)
save("projet-universitaire.html", university)
print("Terminé. Les anciennes versions sont conservées en .bak.")
