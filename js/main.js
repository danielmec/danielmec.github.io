document.addEventListener('DOMContentLoaded', () => {

    // Project filter. A project can belong to several categories (space separated).
    const filters  = document.querySelectorAll('.filters button');
    const projects = document.querySelectorAll('.project');

    filters.forEach(button => {
        button.addEventListener('click', () => {
            filters.forEach(b => b.setAttribute('aria-pressed', String(b === button)));
            const filter = button.dataset.filter;
            projects.forEach(project => {
                project.hidden = filter !== 'all' &&
                    !project.dataset.category.split(' ').includes(filter);
            });
        });
    });

    // Contact form: opens the visitor's mail client with the message filled in.
    const form = document.getElementById('contactForm');
    if (form) {
        form.addEventListener('submit', e => {
            e.preventDefault();
            const { name, email, subject, message } = Object.fromEntries(new FormData(form));
            const body = `Name: ${name}\nEmail: ${email}\n\n${message}`;
            window.location.href = `mailto:danielmeco20@gmail.com?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
        });
    }
});
