import os
import re


def find_html_files(directory):
    html_files = []
    for dirpath, _, filenames in os.walk(directory):
        for filename in filenames:
            if filename.endswith(".html"):
                dir_string_list = dirpath.split("/")
                html_files.append(os.path.join(dirpath, filename))
    return html_files
    


def write_html(path):
    f = open(path, "r")
    content = f.read()
    
    global_script = """<script id="global-script">
    let activeAccordions = new Set()
document.getElementById("main-content").appendChild(document.getElementById("content"))
document.getElementById("content").hidden = false
if (sessionStorage.getItem("accordions")) {
    let activeIDs = sessionStorage.getItem("accordions").split(' ')
    for(id of activeIDs) {
        let activeElement = document.getElementById(id)
        activeElement.classList.add("active")
        viewPanel(activeElement)
        activeAccordions.add(id)
    }
}

function viewPanel(element) {
    var panel = element.nextElementSibling;
    if (panel.style.display === "block") {
      panel.style.display = "none";
    } else {
      panel.style.display = "block";
    }
}

var acc = document.getElementsByClassName("accordion");
var i;

for (let i = 0; i < acc.length; i++) {
  acc[i].addEventListener("click", function() {
    this.classList.toggle("active");
    if (this.classList.contains("active")) {
        activeAccordions.add(this.id)
    } else {
        activeAccordions.delete(this.id)
    }
    sessionStorage.setItem("accordions", [...activeAccordions].join(" "))
    viewPanel(this)
    console.log(":", sessionStorage.getItem("accordions"))
  });
}



for (const  element of document.getElementById("wide-menu").getElementsByTagName("a")) {
    element.addEventListener("click", function() {
        if (element.id) {
            sessionStorage.setItem("chosenPage", element.id)
        }
    })
}

let chosenPage = sessionStorage.getItem("chosenPage")

if(chosenPage) {
    if(window.location.href.includes(chosenPage)) {
        document.getElementById(chosenPage).classList.add("chosen-page")
    }
}

// Hamburger-meny på mobil
const menuToggle = document.getElementById("menu-toggle");
const wideMenu = document.getElementById("wide-menu");
if (menuToggle && wideMenu) {
    menuToggle.addEventListener("click", function () {
        const isOpen = wideMenu.classList.toggle("open");
        menuToggle.setAttribute("aria-expanded", isOpen ? "true" : "false");
    });
    // Lukk menyen når man velger en lenke (typisk mobilatferd)
    for (const link of wideMenu.getElementsByTagName("a")) {
        link.addEventListener("click", function () {
            wideMenu.classList.remove("open");
            menuToggle.setAttribute("aria-expanded", "false");
        });
    }
}
</script>"""

    substitution = ['<script id="global-script">(.*?)</script>', global_script]
    text_handler = re.compile(substitution[0], re.DOTALL)
    content = text_handler.sub(substitution[1], content)
    
    build = "/vvilhome"
    build = ""
    frame = f"""<main id="global-frame">
    <div id="top-bar">
    <button id="menu-toggle" aria-label="Åpne meny" aria-expanded="false">
        <i class="fa fa-bars" aria-hidden="true"></i>
    </button>
    <a style="height: 90%; font-size: 25px; margin-left: 5px;" href="{build}/index.html">
        <i class="fa fa-home" aria-hidden="true" style="color: white;"></i>
    </a>
    <span style="margin-left: auto; color: white" class="top-bar-title">
        VESTNES VARFJELL
    </span>
    <img src="{build}/logo.png" width="5%" style="margin-left: auto;">
    </div>
    <div id="main-content">
    <div id="wide-menu">
        <button class="accordion" id="theclub">Klubben</button>
        <div class="panel level-one">
            <table class="menu-table">
                <tr>
                    <td></td>
                    <td>
                        <a href="{build}/theclub/about.html" id="about">Om oss</a>
                    </td>
                </tr>
                <tr>
                    <td></td>
                    <td>
                        <a href="{build}/theclub/membership.html" id="membership">Medlemskap</a>
                    </td>
                </tr>
                <tr>
                    <td></td>
                    <td>
                        <a href="{build}/theclub/theclub-leaders.html" id="club-leaders">Ledelse</a>
                    </td>
                </tr>
            </table>            
        </div>

        <button class="accordion" id="allidrett">Allidrett</button>
        <div class="panel level-one">
            <table class="menu-table">
                <tr>
                    <td></td>
                    <td>
                        <a href="{build}/allidrett/allidrett-contact.html" id="allidrett-contact">Kontaktpersoner</a>
                    </td>
                </tr>
                <tr>
                    <td></td>
                    <td>
                        <a href="/vvilhome/allidrett/allidrett-activities.html" id="allidrett-activities">Aktiviteter</a>
                    </td>
                </tr>
                <tr>
                    <td></td>
                    <td>
                        <a href="/vvilhome/allidrett/allidrett-prices.html" id="allidrett-prices">Treningsavgifter</a>
                    </td>
                </tr>
            </table>
        </div>


        <button class="accordion" id="football">Fotball</button>
        <div class="panel level-one">
            <table class="menu-table">
                <tr>
                    <td></td>
                    <td>
                        <a href="{build}/football/football-leaders.html" id="football-leaders">Gruppeledelse</a>
                    </td>
                </tr>
                <tr>
                    <td></td>
                    <td>
                        <a href="{build}/football/football-teams.html" id="football-teams">Lagene</a>
                    </td>
                </tr>
                <tr>
                    <td></td>
                    <td>
                        <a href="{build}/football/football-prices.html" id="football-prices">Treningsavgifter</a>
                    </td>
                </tr>
            </table>
        </div>

        <button class="accordion" id="handball">Håndball</button>
        <div class="panel level-one">
            <table class="menu-table">
                <tr>
                    <td></td>
                    <td>
                        <a href="{build}/handball/handball-leaders.html" id="handball-info">Gruppeledelse</a>
                    </td>
                </tr>
                <tr>
                    <td></td>
                    <td>
                        <a href="{build}/handball/handball-teams.html" id="handball-teams">Lagene</a>
                    </td>
                </tr>
                <tr>
                    <td></td>
                    <td>
                        <a href="{build}/handball/handball-prices.html" id="handball-prices">Treningsavgifter</a>
                    </td>
                </tr>
            </table>
        </div>

        <button class="accordion" id="Karate">Karate</button>
        <div class="panel level-one">
            <table class="menu-table">
                <tr>
                    <td></td>
                    <td>
                        <a href="{build}/karate/karate-leaders.html" id="karate-leaders">Gruppeledelse</a>
                    </td>
                </tr>
                <tr>
                    <td></td>
                    <td>
                        <a href="{build}/karate/karate-teams.html" id="karate-teams">Lagene</a>
                    </td>
                </tr>
                <tr>
                    <td></td>
                    <td>
                        <a href="{build}/karate/karate-prices.html" id="karate-prices">Treningsavgifter</a>
                    </td>
                </tr>
            </table>
        </div>

        <button class="accordion" id="fit4u">Fit4U</button>
        <div class="panel level-one">
            <table class="menu-table">
                <tr>
                    <td></td>
                    <td>
                        <a href="{build}/fit4u/fit4u-leaders.html" id="fit4u-leaders">Gruppeledelse</a>
                    </td>
                </tr>
                <tr>
                    <td></td>
                    <td>
                        <a href="{build}/fit4u/fit4u-activities.html" id="fit4u-activities">Treninger</a>
                    </td>
                </tr>
                <tr>
                    <td></td>
                    <td>
                        <a href="{build}/fit4u/fit4u-prices.html" id="fit4u-prices">Treningsavgifter</a>
                    </td>
                </tr>
            </table>
        </div>

        <button class="accordion" id="sykkel">Sykkel</button>
        <div class="panel level-one">
            <table class="menu-table">
                <tr>
                    <td></td>
                    <td>
                        <a href="{build}/sykkel/sykkel-leaders.html" id="sykkel-leaders">Gruppeledelse</a>
                    </td>
                </tr>
                <tr>
                    <td></td>
                    <td>
                        <a href="{build}/sykkel/sykkel-activities.html" id="sykkel-activities">Treninger</a>
                    </td>
                </tr>
                <tr>
                    <td></td>
                    <td>
                        <a href="{build}/sykkel/sykkel-prices.html" id="sykkel-prices">Treningsavgifter</a>
                    </td>
                </tr>
            </table>
        </div>
        
        <button class="accordion" id="kravmaga">Krav maga</button>
        <div class="panel level-one">
            <table class="menu-table">
                <tr>
                    <td></td>
                    <td>
                        <a href="{build}/kravmaga/kravmaga-leaders.html" id="kravmaga-leaders">Gruppeledelse</a>
                    </td>
                </tr>
                <tr>
                    <td></td>
                    <td>
                        <a href="{build}/kravmaga/kravmaga-activities.html" id="kravmaga-activities">Treninger</a>
                    </td>
                </tr>
                <tr>
                    <td></td>
                    <td>
                        <a href="{build}/kravmaga/kravmaga-prices.html" id="kravmaga-prices">Treningsavgifter</a>
                    </td>
                </tr>
            </table>
        </div>

        <a href="{build}/pages/bruktbutikken.html" id="bruktbutikken">Bruktbutikken</a>
        

    </div>
</div>
</main>"""

    
    substitution = ['<main id="global-frame">(.*?)</main>', frame]
    text_handler = re.compile(substitution[0], re.DOTALL)
    content = text_handler.sub(substitution[1], content)

    styles = f"""<head id="general">
        <meta charset="UTF-8">
        <link rel="stylesheet" href="{build}/styles/global_styles.css">
        <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
</head>"""
    
    substitution = ['<head id="general">(.*?)</head>', styles]
    text_handler = re.compile(substitution[0], re.DOTALL)
    content = text_handler.sub(substitution[1], content)
    content = content.replace('<html>', "<html lang='no'>")
    
    
    f.close()
    f = open(path, "w")
    f.write(content)

    f.close()
    
directory_path = "/home/sindre/web/vvilhome"
html_files = find_html_files(directory_path)

crnt_split = os.getcwd().split("/")
for file_path in html_files:
    write_html(file_path)
