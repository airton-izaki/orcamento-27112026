document.addEventListener('DOMContentLoaded', () => {
    document.querySelectorAll('.form-ajax[data-resultado-modal]').forEach((form) => {
        const modalElement = document.getElementById(form.dataset.resultadoModal);
        if (!modalElement) return;

        const modal = new bootstrap.Modal(modalElement);
        const title = modalElement.querySelector('.js-resultado-titulo');
        const message = modalElement.querySelector('.js-resultado-mensagem');
        const icon = modalElement.querySelector('.js-resultado-icone');
        const submitButton = form.querySelector('[type="submit"]');
        let redirectUrl = null;

        form.addEventListener('submit', async (event) => {
            event.preventDefault();
            submitButton.disabled = true;

            try {
                const response = await fetch(form.action, {
                    method: 'POST',
                    body: new FormData(form),
                    headers: {
                        'X-Requested-With': 'XMLHttpRequest',
                        'Accept': 'application/json'
                    }
                });
                const data = await response.json();

                title.textContent = data.titulo || (response.ok ? 'Concluído' : 'Não foi possível cadastrar');
                message.textContent = data.mensagem || 'Ocorreu um erro ao processar o cadastro.';
                redirectUrl = response.ok ? data.redirect_url : null;
                icon.textContent = response.ok ? '✓' : '!';
                icon.classList.toggle('grupo-modal-icon-erro', !response.ok);
                modal.show();
            } catch (error) {
                title.textContent = 'Erro de conexão';
                message.textContent = 'Não foi possível enviar o cadastro. Verifique sua conexão e tente novamente.';
                redirectUrl = null;
                icon.textContent = '!';
                icon.classList.add('grupo-modal-icon-erro');
                modal.show();
            } finally {
                submitButton.disabled = false;
            }
        });

        modalElement.addEventListener('hidden.bs.modal', () => {
            if (redirectUrl) window.location.assign(redirectUrl);
        });
    });
});
