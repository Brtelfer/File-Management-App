//  Include GSAP library for animations -->
// Source: From code pen
        class MouseCursor {
            constructor() {
                this.page = document.querySelector('#page');
                const cursor = document.querySelector('.c-cursor__pointer');
                gsap.to(cursor, { autoAlpha: 0 });
            }

            moveMousePos(e) {
                const mousePosX = e.clientX;
                const mousePosY = e.clientY;
                const cursor = document.querySelector('.c-cursor__pointer');

                if (e.target.classList.contains('c-magnetic')) return;

                gsap.to(cursor, 0.5, {
                    x: mousePosX,
                    y: mousePosY,
                    ease: "power4.out",
                });
            }

            enterMouse() {
                const cursor = document.querySelector('.c-cursor__pointer');
                gsap.to(cursor, 1, {
                    autoAlpha: 1,
                    ease: "power4.in",
                });
            }

            handleMousePos() {
                this.page.addEventListener('mouseenter', this.enterMouse.bind(this));
                this.page.addEventListener('mousemove', this.moveMousePos.bind(this), false);
            }

            updateOnHover(e) {
                const { tagName, classList } = e.target;

                if (tagName === 'LABEL' ||
                    tagName === 'A' ||
                    tagName === 'BUTTON' ||
                    classList.contains('is-cursor-hover') ||
                    (e.target.parentElement.tagName === 'A' && e.target.tagName === 'IMG')
                ) {
                    document.querySelector('html').classList.toggle('is-hover');
                }
            }

            handleLinkHover() {
                this.page.addEventListener('mouseover', this.updateOnHover.bind(this));
                this.page.addEventListener('mouseout', this.updateOnHover.bind(this));
            }

            render() {
                this.handleMousePos();
                this.handleLinkHover();
            }
        }

        const mouseCursor = new MouseCursor();
        mouseCursor.render();