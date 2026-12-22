// <video-youtube>: fachada de un video de YouTube.
//
// El HTML trae un enlace normal al video, con la miniatura alojada en este sitio: sin JavaScript
// funciona igual (abre YouTube). Con JavaScript, al pulsar se cambia el enlace por el reproductor
// de youtube-nocookie.com. Antes de pulsar no se hace ninguna petición a YouTube (ni cookies,
// ni ~1 MB de scripts del reproductor por cada video).

class VideoYoutube extends HTMLElement {
	connectedCallback() {
		const enlace = this.querySelector<HTMLAnchorElement>('a.video');
		const id = this.dataset.id;
		if (!enlace || !id || this.dataset.listo) return;
		this.dataset.listo = 'true';

		enlace.addEventListener('click', (evento) => {
			// Ctrl/Cmd + clic o clic central: dejar que se abra en otra pestaña, como cualquier enlace.
			if (evento.ctrlKey || evento.metaKey || evento.shiftKey || evento.button !== 0) return;
			evento.preventDefault();
			const titulo = this.querySelector('.video__titulo')?.textContent ?? 'Video de YouTube';
			const marco = document.createElement('iframe');
			marco.src = `https://www.youtube-nocookie.com/embed/${encodeURIComponent(id)}?autoplay=1&rel=0`;
			marco.title = titulo;
			marco.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
			marco.allowFullscreen = true;
			marco.referrerPolicy = 'strict-origin-when-cross-origin';
			// Un iframe no puede ir dentro de un enlace: se arma una caja nueva con el reproductor
			// y el mismo título y canal debajo (sin el texto oculto "Reproducir video:").
			const caja = document.createElement('div');
			caja.className = 'video';
			const texto = enlace.querySelector('.video__texto')!;
			texto.querySelector('.sr-only')?.remove();
			caja.append(marco, texto);
			enlace.replaceWith(caja);
			// El foco pasa al reproductor para que el teclado siga donde estaba la persona.
			marco.focus();
		});
	}
}

customElements.define('video-youtube', VideoYoutube);
