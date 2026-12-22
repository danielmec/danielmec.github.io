// Shared header, injected as first child of <body>.
(function () {
    const NAV_LINKS = [
        { href: 'index.html',    key: 'nav.home',     label: 'Home' },
        { href: 'about.html',    key: 'nav.about',    label: 'About' },
        { href: 'projects.html', key: 'nav.projects', label: 'Projects' },
        { href: 'contact.html',  key: 'nav.contact',  label: 'Contact' },
    ];

    document.addEventListener('DOMContentLoaded', function () {
        const page = window.location.pathname.split('/').pop() || 'index.html';

        const links = NAV_LINKS.map(({ href, key, label }) =>
            `<a href="${href}"${href === page ? ' aria-current="page"' : ''} data-i18n="${key}">${label}</a>`
        ).join('');

        document.body.insertAdjacentHTML('afterbegin', `
    <header class="site-header">
        <div class="container">
            <a class="site-name" href="index.html">Daniel Meco</a>
            <nav class="site-nav">
                ${links}
                <button type="button" class="lang-button" id="langToggle">Italiano</button>
            </nav>
        </div>
    </header>`);

        document.getElementById('langToggle').addEventListener('click', () => I18n.toggle());
    });
})();
