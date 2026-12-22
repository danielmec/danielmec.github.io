// Translations EN / IT. The English text is also in the HTML as fallback.

const translations = {
    en: {
        'nav.home':     'Home',
        'nav.about':    'About',
        'nav.projects': 'Projects',
        'nav.contact':  'Contact',

        // Home
        'home.role':     'Computer engineer, Rimini, Italy',
        'home.p1':       "I'm a Master's student in Computer Engineering at the University of Bologna. I build web, desktop and cross-platform applications, and I'm interested in distributed systems and artificial intelligence.",
        'home.p2':       "I'm currently available for work opportunities.",
        'home.projects': 'Selected projects',
        'home.all':      'All projects',

        // Projects
        'projects.title':          'Projects',
        'projects.intro':          'University and personal projects.',
        'projects.filter.all':     'All',
        'projects.filter.web':     'Web',
        'projects.filter.desktop': 'Desktop',
        'projects.filter.mobile':  'Mobile',
        'projects.filter.pm':      'Project management',
        'projects.source':         'Source code',
        'projects.notebook':       'Open the notebook',
        'projects.report':         'Read the report (in Italian)',

        'project.centroplus': 'Project Management exam at the University of Bologna: the simulated management of a web and mobile app for a chain of sports centres. It follows a Scrum project from scoping to closing, including business case, backlog, Monte Carlo forecasts, risk management and AgileEVM.',
        'project.rag':        'Question answering on Italian texts. A retrieval module finds the relevant documents and a generation module answers from them, which reduces hallucinations and allows updated answers without retraining the model.',
        'project.escape':     'Real-time multiplayer web game in which a team solves puzzles together before the time runs out. Live communication between players uses Socket.io.',
        'project.fitflow':    'Gym management app for iOS, macOS, Android and desktop. It handles customers, personal trainers, workout plans, equipment and bookings.',
        'project.risk':       'Multiplayer desktop version of the board game Risk, written entirely in Scala with a modular, functional architecture. It can be played locally or online.',
        'project.analyzer':   'Desktop tool that scans a Java project, extracts the dependencies between classes and shows them as an interactive graph, with statistics on the analysed files.',
        'project.honeypot':   'Distributed system that simulates vulnerable services (login page, SSH server, file uploader) to record intrusion attempts in real time. It includes a live dashboard with a map, LLM-based attack analysis, containerised microservices and a CI/CD pipeline.',

        // About
        'about.title':  'About',
        'about.p1':     "My name is Daniel Meco and I'm a Master's student in Computer Engineering at the University of Bologna, where I also completed my Bachelor's degree in 2024. I live in Rimini.",
        'about.p2':     'So far I have worked on web applications, cross-platform apps, desktop tools and multiplayer games, mostly as university projects.',
        'about.edu':    'Education',
        'about.edu.master.date':     '2024 – present',
        'about.edu.master':          "Master's degree in Computer Engineering",
        'about.edu.unibo':           'University of Bologna',
        'about.edu.master.p':        'Software engineering, distributed systems and artificial intelligence.',
        'about.edu.bachelor':        "Bachelor's degree in Computer Engineering",
        'about.edu.bachelor.p':      'Algorithms, data structures, web development, databases and object-oriented programming.',
        'about.edu.highschool':      'Technical high school diploma, Computer Science',
        'about.edu.highschool.p':    'Final mark 100/100. Programming, networks and electronics.',
        'about.skills':          'Skills',
        'about.skills.frontend': 'Frontend',
        'about.skills.backend':  'Backend',
        'about.skills.db':       'Databases',
        'about.skills.tools':    'Tools',
        'about.skills.cli':      'Git, GitHub, command line, .NET MAUI, Electron',
        'about.interests':       'Interests',
        'about.interests.p':     'New technologies, artificial intelligence, hackathons, tech reading and video games.',

        // Contact
        'contact.title':         'Contact',
        'contact.intro':         'For work opportunities, projects or questions, write to me by email or use the form below.',
        'contact.details':       'Details',
        'contact.location':      'Location',
        'contact.location.v':    'Rimini, Italy',
        'contact.form':          'Send a message',
        'contact.form.name':     'Name',
        'contact.form.email':    'Email',
        'contact.form.subject':  'Subject',
        'contact.form.message':  'Message',
        'contact.form.btn':      'Send message',
        'contact.form.hint':     'The message opens in your email app, ready to send.',
    },

    it: {
        'nav.home':     'Home',
        'nav.about':    'Chi sono',
        'nav.projects': 'Progetti',
        'nav.contact':  'Contatti',

        // Home
        'home.role':     'Ingegnere informatico, Rimini',
        'home.p1':       "Studio Ingegneria Informatica (laurea magistrale) all'Università di Bologna. Sviluppo applicazioni web, desktop e multipiattaforma, e mi interessano i sistemi distribuiti e l'intelligenza artificiale.",
        'home.p2':       'Al momento sono disponibile per opportunità di lavoro.',
        'home.projects': 'Progetti selezionati',
        'home.all':      'Tutti i progetti',

        // Projects
        'projects.title':          'Progetti',
        'projects.intro':          'Progetti universitari e personali.',
        'projects.filter.all':     'Tutti',
        'projects.filter.web':     'Web',
        'projects.filter.desktop': 'Desktop',
        'projects.filter.mobile':  'Mobile',
        'projects.filter.pm':      'Project management',
        'projects.source':         'Codice sorgente',
        'projects.notebook':       'Apri il notebook',
        'projects.report':         'Leggi la relazione',

        'project.centroplus': "Elaborato di Project Management all'Università di Bologna: la gestione simulata di un'app web e mobile per una catena di centri sportivi. Segue un progetto Scrum dallo scoping alla chiusura, con business case, backlog, previsioni Monte Carlo, gestione dei rischi e AgileEVM.",
        'project.rag':        'Question answering su testi in italiano. Un modulo di retrieval trova i documenti rilevanti e un modulo di generazione risponde a partire da quelli: così si riducono le allucinazioni e le risposte restano aggiornate senza riaddestrare il modello.',
        'project.escape':     'Gioco web multiplayer in tempo reale in cui una squadra risolve enigmi prima che scada il tempo. La comunicazione tra i giocatori usa Socket.io.',
        'project.fitflow':    'App per la gestione di una palestra, per iOS, macOS, Android e desktop. Gestisce clienti, personal trainer, piani di allenamento, attrezzature e prenotazioni.',
        'project.risk':       "Versione desktop multiplayer di Risiko, scritta interamente in Scala con un'architettura modulare e funzionale. Si gioca in locale oppure online.",
        'project.analyzer':   'Strumento desktop che analizza un progetto Java, estrae le dipendenze tra le classi e le mostra in un grafo interattivo, con statistiche sui file analizzati.',
        'project.honeypot':   'Sistema distribuito che simula servizi vulnerabili (pagina di login, server SSH, caricamento file) per registrare in tempo reale i tentativi di intrusione. Comprende una dashboard con mappa, analisi degli attacchi tramite LLM, microservizi in container e una pipeline CI/CD.',

        // About
        'about.title':  'Chi sono',
        'about.p1':     "Mi chiamo Daniel Meco e studio Ingegneria Informatica (laurea magistrale) all'Università di Bologna, dove ho completato anche la triennale nel 2024. Vivo a Rimini.",
        'about.p2':     'Finora ho lavorato ad applicazioni web, app multipiattaforma, strumenti desktop e giochi multiplayer, soprattutto come progetti universitari.',
        'about.edu':    'Formazione',
        'about.edu.master.date':     '2024 – in corso',
        'about.edu.master':          'Laurea magistrale in Ingegneria Informatica',
        'about.edu.unibo':           'Università di Bologna',
        'about.edu.master.p':        'Ingegneria del software, sistemi distribuiti e intelligenza artificiale.',
        'about.edu.bachelor':        'Laurea triennale in Ingegneria Informatica',
        'about.edu.bachelor.p':      'Algoritmi, strutture dati, sviluppo web, basi di dati e programmazione a oggetti.',
        'about.edu.highschool':      'Diploma tecnico industriale, Informatica',
        'about.edu.highschool.p':    'Voto finale 100/100. Programmazione, reti ed elettronica.',
        'about.skills':          'Competenze',
        'about.skills.frontend': 'Frontend',
        'about.skills.backend':  'Backend',
        'about.skills.db':       'Database',
        'about.skills.tools':    'Strumenti',
        'about.skills.cli':      'Git, GitHub, riga di comando, .NET MAUI, Electron',
        'about.interests':       'Interessi',
        'about.interests.p':     'Nuove tecnologie, intelligenza artificiale, hackathon, letture tecniche e videogiochi.',

        // Contact
        'contact.title':         'Contatti',
        'contact.intro':         'Per opportunità di lavoro, progetti o domande puoi scrivermi per email o usare il modulo qui sotto.',
        'contact.details':       'Recapiti',
        'contact.location':      'Dove sono',
        'contact.location.v':    'Rimini, Italia',
        'contact.form':          'Scrivimi un messaggio',
        'contact.form.name':     'Nome',
        'contact.form.email':    'Email',
        'contact.form.subject':  'Oggetto',
        'contact.form.message':  'Messaggio',
        'contact.form.btn':      'Invia messaggio',
        'contact.form.hint':     'Il messaggio si apre nella tua app di posta, pronto da inviare.',
    }
};

const I18n = (() => {
    const STORAGE_KEY = 'dm_lang';
    let current = localStorage.getItem(STORAGE_KEY) === 'it' ? 'it' : 'en';

    function applyTranslations() {
        document.documentElement.lang = current;
        document.querySelectorAll('[data-i18n]').forEach(el => {
            const text = translations[current][el.dataset.i18n];
            if (text) el.textContent = text;
        });
        const button = document.getElementById('langToggle');
        if (button) {
            button.textContent = current === 'en' ? 'Italiano' : 'English';
            button.lang = current === 'en' ? 'it' : 'en';
        }
    }

    function toggle() {
        current = current === 'en' ? 'it' : 'en';
        localStorage.setItem(STORAGE_KEY, current);
        applyTranslations();
    }

    return { applyTranslations, toggle };
})();

window.I18n = I18n;

document.addEventListener('DOMContentLoaded', () => I18n.applyTranslations());
