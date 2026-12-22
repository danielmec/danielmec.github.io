// Shared footer, injected as last child of <body>.
(function () {
    document.addEventListener('DOMContentLoaded', function () {
        document.body.insertAdjacentHTML('beforeend', `
    <footer class="site-footer">
        <div class="container">
            <p>&copy; 2026 Daniel Meco</p>
            <ul class="link-list">
                <li><a href="https://github.com/danielmec">GitHub</a></li>
                <li><a href="https://www.linkedin.com/in/daniel-meco-62a2a9253/">LinkedIn</a></li>
                <li><a href="mailto:danielmeco20@gmail.com">Email</a></li>
            </ul>
        </div>
    </footer>`);
    });
})();
