from flask import Flask, render_template_string

app = Flask(__name__)

# ==========================================
# 🌐 사이트 기본 정보
# ==========================================

# 브라우저 탭 제목
SITE_TITLE = "Happy New Year 2027"

# SNS 공유 제목
OG_TITLE = "🎆 Happy New Year 2027"

SITE_DESCRIPTION = (
    "2027년 새해 복 많이 받아! 🎉 " "너를 위해 준비한 특별한 새해 선물 💖"
)

# 🌐 Vercel 배포 주소
SITE_URL = "https://happy-2027-tau.vercel.app/"

# 💬 카카오톡 / 인스타그램 공유 이미지
OG_IMAGE = SITE_URL + "/static/newyear-preview.png"

# ==========================================
# 🎆 HAPPY NEW YEAR 2027
# 친구에게 보내는 특별한 새해 축하 사이트
# ==========================================

# 💖 원하는 문구로 수정할 수 있어!
FRIEND_NAME = "소중한 친구들에게"

MAIN_MESSAGE = "2027년에도 우리 함께 행복하자! 💖"

LETTER_TITLE = "너에게 보내는 새해 편지 💌"

LETTER_MESSAGE = """
2027년 새해가 밝았어! 🎉

지난 한 해 동안 정말 고마웠어.

함께 웃었던 순간들,
서로 응원했던 시간들,
그리고 소소하지만 행복했던 기억들까지.

2027년에는 네가 바라는 모든 일이
하나씩 이루어졌으면 좋겠어.

힘든 날보다 웃는 날이 더 많고,
걱정보다 행복이 더 가득하길 바라!

새해 복 많이 받아! 💖
"""

HTML = r"""
<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <!-- ================================== -->
    <!-- 🌐 브라우저 탭 제목 -->
    <!-- ================================== -->

    <title>{{ site_title }}</title>

    <!-- ================================== -->
    <!-- 🎆 브라우저 탭 아이콘 -->
    <!-- ================================== -->

    <link
        rel="icon"
        type="image/png"
        href="{{ url_for('static', filename='favicon.png', v='3') }}"
    >

    <!-- ================================== -->
    <!-- 💬 카카오톡 / SNS 공유 미리보기 -->
    <!-- ================================== -->

    <meta
        name="description"
        content="{{ site_description }}"
    >

    <meta property="og:type" content="website">

    <meta
        property="og:title"
        content="{{ og_title }}"
    >
    
    <meta
        property="og:description"
        content="{{ site_description }}"
    >

    <meta
        property="og:url"
        content="{{ site_url }}"
    >

    <meta
        property="og:image"
        content="{{ og_image }}"
    >

    <meta
        property="og:image:alt"
        content="2027년 새해 축하 이미지"
    >

    <meta property="og:locale" content="ko_KR">

    <!-- ================================== -->
    <!-- 📱 추가 SNS 미리보기 설정 -->
    <!-- ================================== -->

    <meta name="twitter:card" content="summary_large_image">

    <meta
        name="twitter:title"
        content="{{ og_title }}"
    >

    <meta
        name="twitter:description"
        content="{{ site_description }}"
    >

    <meta
        name="twitter:image"
        content="{{ og_image }}"
    >

    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        :root {
            --gold: #ffe4a3;
            --pink: #ff9ac8;
            --white: #fff8fc;
        }

        body {
            min-height: 100vh;
            min-height: 100dvh;
            overflow-x: hidden;
            background:
                radial-gradient(
                    ellipse at 50% 100%,
                    #30204f 0%,
                    #14132d 48%,
                    #060817 100%
                );
            color: var(--white);
            font-family:
                "Malgun Gothic",
                "Apple SD Gothic Neo",
                sans-serif;
            text-align: center;
        }

        /* 반짝이는 별 */
        #stars {
            position: fixed;
            inset: 0;
            overflow: hidden;
            pointer-events: none;
            z-index: 0;
        }

        .star {
            position: absolute;
            width: 3px;
            height: 3px;
            background: white;
            border-radius: 50%;
            box-shadow: 0 0 8px white;
            animation: twinkle 2s infinite alternate;
        }

        @keyframes twinkle {
            from {
                opacity: 0.15;
                transform: scale(0.5);
            }
            to {
                opacity: 1;
                transform: scale(1.4);
            }
        }

        /* 불꽃놀이 캔버스 */
        #fireworks {
            position: fixed;
            inset: 0;
            width: 100%;
            height: 100%;
            pointer-events: none;
            z-index: 1;
        }

        /* 메인 화면 */
        .screen {
            position: relative;
            z-index: 2;
            min-height: 100vh;
            min-height: 100dvh;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            padding: 45px 20px;
        }

        .hidden {
            display: none !important;
        }

        .moon {
            font-size: 65px;
            margin-bottom: 25px;
            filter: drop-shadow(0 0 25px #ffe4a388);
            animation: float 4s ease-in-out infinite;
        }

        @keyframes float {
            0%, 100% {
                transform: translateY(0);
            }
            50% {
                transform: translateY(-12px);
            }
        }

        .small-title {
            font-size: 15px;
            letter-spacing: 5px;
            color: var(--gold);
            margin-bottom: 20px;
        }

        .count-title {
            font-size: clamp(25px, 6vw, 48px);
            line-height: 1.5;
            margin-bottom: 25px;
        }

        #countdown {
            font-size: clamp(32px, 8vw, 75px);
            font-weight: bold;
            letter-spacing: 3px;
            color: var(--gold);
            text-shadow:
                0 0 15px #ffd27a77,
                0 0 35px #ffd27a44;
            margin-bottom: 25px;
        }

        .description {
            color: #d4cce7;
            font-size: 15px;
            line-height: 2;
        }

        button {
            border: none;
            cursor: pointer;
            font-family: inherit;
            transition: transform 0.2s, box-shadow 0.2s;
        }

        button:hover {
            transform: translateY(-3px);
        }

        button:focus-visible {
            outline: 3px solid white;
            outline-offset: 4px;
        }

        .preview-btn {
            margin-top: 35px;
            padding: 13px 25px;
            border-radius: 30px;
            color: white;
            background: #ffffff18;
            border: 1px solid #ffffff55;
            backdrop-filter: blur(8px);
        }

        /* 새해 축하 화면 */
        .celebration {
            animation: appear 1.5s ease both;
        }

        @keyframes appear {
            from {
                opacity: 0;
                transform: translateY(30px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        .year {
            font-size: clamp(75px, 20vw, 170px);
            font-weight: 900;
            line-height: 1.2;
            color: var(--gold);
            text-shadow:
                0 0 20px #ffcb7e88,
                0 0 65px #ff8cbb55;
            animation: glow 2s ease-in-out infinite alternate;
        }

        @keyframes glow {
            from {
                filter: brightness(0.9);
            }
            to {
                filter: brightness(1.3);
            }
        }

        .happy-title {
            font-size: clamp(25px, 6vw, 55px);
            letter-spacing: 3px;
            margin: 15px 0;
            color: white;
        }

        .friend-name {
            margin-top: 20px;
            color: var(--pink);
            font-size: clamp(19px, 4vw, 28px);
        }

        .main-message {
            margin-top: 22px;
            font-size: clamp(16px, 3vw, 21px);
            line-height: 2;
            color: #f9eaf3;
        }

        .letter-btn {
            margin-top: 35px;
            padding: 17px 34px;
            border-radius: 40px;
            background: linear-gradient(
                135deg,
                #ff9ac8,
                #ffcfaa
            );
            color: #41213b;
            font-size: 17px;
            font-weight: bold;
            box-shadow: 0 5px 30px #ff9ac855;
        }

        .letter-btn:hover {
            box-shadow: 0 8px 40px #ff9ac899;
        }

        /* 편지 팝업 */
        .modal {
            position: fixed;
            inset: 0;
            z-index: 10;
            background: #050611cc;
            backdrop-filter: blur(10px);
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 20px;
        }

        .letter-card {
            position: relative;
            width: min(100%, 520px);
            max-height: 85vh;
            max-height: 85dvh;
            overflow-y: auto;
            padding: 45px 30px;
            border-radius: 25px;
            background: linear-gradient(
                145deg,
                #fffaf3,
                #ffe9f2
            );
            color: #50364b;
            box-shadow: 0 20px 80px #0008;
            animation: appear 0.5s ease;
        }

        .letter-card h2 {
            color: #c05b89;
            margin-bottom: 25px;
            font-size: 25px;
        }

        .letter-text {
            white-space: pre-line;
            line-height: 2;
            font-size: 16px;
        }

        .close-btn {
            position: absolute;
            right: 15px;
            top: 12px;
            background: transparent;
            color: #80576f;
            font-size: 30px;
            padding: 5px 10px;
        }

        .footer {
            margin-top: 45px;
            font-size: 12px;
            color: #ffffff88;
        }

        @media (max-width: 480px) {
            .letter-card {
                padding: 45px 20px 30px;
            }

            .small-title {
                letter-spacing: 2px;
            }

            #countdown {
                letter-spacing: 0;
            }
        }

        @media (prefers-reduced-motion: reduce) {
            *, *::before, *::after {
                       animation-duration: 0.01ms !important;
                animation-iteration-count: 1 !important;
                transition-duration: 0.01ms !important;
            }
        }
    </style>
</head>

<body>

    <!-- 별 -->
    <div id="stars"></div>

    <!-- 불꽃놀이 -->
    <canvas id="fireworks"></canvas>

    <!-- 카운트다운 화면 -->
    <main id="count-screen" class="screen">

        <div class="moon">🌙</div>

        <p class="small-title">
            THE FINAL COUNTDOWN
        </p>

        <h1 class="count-title">
            2027년까지<br>
            얼마 남지 않았어! ✨
        </h1>

        <div id="countdown" role="timer">
            00:00:00:00
        </div>

        <p class="description">
            새로운 시작을 함께 기다려 줘.<br>
            곧 특별한 선물이 도착할 거야 💖
        </p>

        <button
            class="preview-btn"
            id="preview-btn"
            type="button"
        >
            🎁 10초 미리보기
        </button>

    </main>

    <!-- 축하 화면 -->
    <section
        id="celebration-screen"
        class="screen hidden celebration"
    >

        <p class="small-title">
            A NEW CHAPTER BEGINS
        </p>

        <div class="year">2027</div>

        <h1 class="happy-title">
            HAPPY NEW YEAR! 🎆
        </h1>

        <p class="friend-name">
            {{ friend_name }}
        </p>

        <p class="main-message">
            {{ main_message }}
        </p>

        <button
            class="letter-btn"
            id="open-letter"
            type="button"
        >
            💌 너에게 온 편지 열어보기
        </button>

        <p class="footer">
            Made with 💖 for 2027
        </p>

    </section>

    <!-- 편지 팝업 -->
    <div
        id="letter-modal"
        class="modal hidden"
        role="dialog"
        aria-modal="true"
        aria-labelledby="letter-title"
    >

        <div class="letter-card">

            <button
                class="close-btn"
                id="close-letter"
                type="button"
                aria-label="편지 닫기"
            >
                &times;
            </button>

            <h2 id="letter-title">
                {{ letter_title }}
            </h2>

            <div class="letter-text">{{ letter_message }}</div>

        </div>

    </div>

    <script>
        // ====================================
        // ⭐ 반짝이는 별 생성
        // ====================================

        const starsContainer = document.getElementById("stars");

        for (let i = 0; i < 100; i++) {
            const star = document.createElement("div");

            star.className = "star";

            star.style.left = Math.random() * 100 + "%";
            star.style.top = Math.random() * 100 + "%";

            star.style.animationDelay =
                Math.random() * 3 + "s";

            star.style.animationDuration =
                (1 + Math.random() * 3) + "s";

            starsContainer.appendChild(star);
        }

        // ====================================
        // ⏳ 새해 카운트다운
        // ====================================

        // 한국 시간 기준 2027년 1월 1일 00:00
        const newYear = new Date(
            "2027-01-01T00:00:00+09:00"
        ).getTime();

        const countdownElement =
            document.getElementById("countdown");

        const countScreen =
            document.getElementById("count-screen");

        const celebrationScreen =
            document.getElementById("celebration-screen");

        let previewMode = false;
        let previewEnd = 0;
        let celebrated = false;

        function formatTime(ms) {
            const days = Math.floor(ms / 86400000);
            const hours = Math.floor(
                (ms % 86400000) / 3600000
            );
            const minutes = Math.floor(
                (ms % 3600000) / 60000
            );
            const seconds = Math.floor(
                (ms % 60000) / 1000
            );

            return [
                String(days).padStart(2, "0"),
                String(hours).padStart(2, "0"),
                String(minutes).padStart(2, "0"),
                String(seconds).padStart(2, "0")
            ].join(":");
        }

        function updateCountdown() {
            if (celebrated) return;

            const now = Date.now();

            const remaining = previewMode
                ? previewEnd - now
                : newYear - now;

            if (remaining <= 0) {
                countdownElement.textContent =
                    "00:00:00:00";

                startCelebration();
                return;
            }

            countdownElement.textContent =
                formatTime(remaining);
        }

        document.getElementById("preview-btn")
            .addEventListener("click", () => {
                previewMode = true;
                previewEnd = Date.now() + 10000;
                updateCountdown();
            });

        const countdownInterval =
            setInterval(updateCountdown, 250);

        updateCountdown();

        // ====================================
        // 🎆 불꽃놀이 애니메이션
        // ====================================

        const canvas =
            document.getElementById("fireworks");

        const ctx = canvas.getContext("2d");

        let particles = [];
        let fireworksRunning = false;
        let animationId = null;

        const reduceMotion = window.matchMedia(
            "(prefers-reduced-motion: reduce)"
        ).matches;

        function resizeCanvas() {
            canvas.width = window.innerWidth;
            canvas.height = window.innerHeight;
        }

        window.addEventListener("resize", resizeCanvas);
        resizeCanvas();

        class Particle {
            constructor(x, y, color, angle, speed) {
                this.x = x;
                this.y = y;
                this.color = color;

                this.vx = Math.cos(angle) * speed;
                this.vy = Math.sin(angle) * speed;

                this.alpha = 1;
                this.gravity = 0.055;
                this.friction = 0.985;
                this.size = 1 + Math.random() * 2.5;
            }

            update() {
                this.vx *= this.friction;
                this.vy *= this.friction;

                this.vy += this.gravity;

                this.x += this.vx;
                this.y += this.vy;

                this.alpha -= 0.012;
            }

            draw() {
                ctx.save();

                ctx.globalAlpha = Math.max(
                    0, this.alpha
                );

                ctx.fillStyle = this.color;
                ctx.shadowBlur = 12;
                ctx.shadowColor = this.color;

                ctx.beginPath();

                ctx.arc(
                    this.x,
                    this.y,
                    this.size,
                    0,
                    Math.PI * 2
                );

                ctx.fill();
                ctx.restore();
            }
        }

        function createFirework() {
            const x =
                canvas.width * (0.15 + Math.random() * 0.7);

            const y =
                canvas.height * (0.1 + Math.random() * 0.55);

            const colors = [
                "#ffda79",
                "#ff91c1",
                "#9cdcff",
                "#c5a3ff",
                "#ffffff",
                "#ffad80"
            ];

            const color = colors[
                Math.floor(Math.random() * colors.length)
            ];

            for (let i = 0; i < 85; i++) {
                const angle =
                    Math.random() * Math.PI * 2;

                const speed =
                    1.5 + Math.random() * 5;

                particles.push(
                    new Particle(
                        x,
                        y,
                        color,
                        angle,
                        speed
                    )
                );
            }
        }

        let lastFirework = 0;

        function animateFireworks(timestamp) {
            if (!fireworksRunning) return;

            ctx.clearRect(
                0,
                0,
                canvas.width,
                canvas.height
            );

            if (timestamp - lastFirework > 650) {
                createFirework();
                lastFirework = timestamp;
            }

            particles = particles.filter(
                particle => particle.alpha > 0
            );

            for (const particle of particles) {
                particle.update();
                particle.draw();
            }

            animationId = requestAnimationFrame(
                animateFireworks
            );
        }

        // ====================================
        // 🎉 새해 축하 화면 전환
        // ====================================

        function startCelebration() {
            if (celebrated) return;

            celebrated = true;
            clearInterval(countdownInterval);

            countScreen.classList.add("hidden");

            celebrationScreen.classList.remove(
                "hidden"
            );

            if (!reduceMotion && ctx) {
                fireworksRunning = true;

                createFirework();
                createFirework();
                createFirework();

                animationId = requestAnimationFrame(
                    animateFireworks
                );
            }
        }

        // ====================================
        // 💌 비밀 편지 팝업
        // ====================================

        const modal =
            document.getElementById("letter-modal");

        const openLetter =
            document.getElementById("open-letter");

        const closeLetter =
            document.getElementById("close-letter");

        function showLetter() {
            modal.classList.remove("hidden");
            closeLetter.focus();
        }

        function hideLetter() {
            modal.classList.add("hidden");
            openLetter.focus();
        }

        openLetter.addEventListener(
            "click",
            showLetter
        );

        closeLetter.addEventListener(
            "click",
            hideLetter
        );

        modal.addEventListener("click", (event) => {
            if (event.target === modal) {
                hideLetter();
            }
        });

        document.addEventListener("keydown", (event) => {
            if (
                event.key === "Escape" &&
                !modal.classList.contains("hidden")
            ) {
                hideLetter();
            }
        });
    </script>

</body>
</html>
"""


@app.route("/")
def home():
    return render_template_string(
        HTML,
        friend_name=FRIEND_NAME,
        main_message=MAIN_MESSAGE,
        letter_title=LETTER_TITLE,
        letter_message=LETTER_MESSAGE.strip(),
        # 🌐 사이트 정보
        site_title=SITE_TITLE,
        site_description=SITE_DESCRIPTION,
        site_url=SITE_URL,
        og_image=OG_IMAGE,
        og_title=OG_TITLE,
    )


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
