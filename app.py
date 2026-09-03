from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <title>Welcome to Physics</title>

    <!-- Tailwind CSS -->
    <script src="https://cdn.tailwindcss.com"></script>

    <script>
        tailwind.config = {
            theme: {
                extend: {
                    animation: {
                        'float': 'float 6s ease-in-out infinite',
                    },
                    keyframes: {
                        float: {
                            '0%, 100%': {
                                transform: 'translateY(0px)'
                            },
                            '50%': {
                                transform: 'translateY(-20px)'
                            }
                        }
                    }
                }
            }
        }
    </script>
</head>

<body class="min-h-screen bg-slate-950 text-white overflow-hidden">

    <!-- Background -->
    <div class="fixed inset-0 -z-10">
        <div class="absolute top-[-100px] left-[-100px]
                    w-96 h-96 bg-purple-600/30
                    rounded-full blur-3xl"></div>

        <div class="absolute bottom-[-100px] right-[-100px]
                    w-96 h-96 bg-blue-600/30
                    rounded-full blur-3xl"></div>
    </div>

    <!-- Navbar -->
    <nav class="w-full px-6 py-5">
        <div class="max-w-6xl mx-auto flex justify-between items-center">

            <div class="font-bold text-xl tracking-wide">
                ⚛️ Physics
            </div>

            <button
                id="themeButton"
                class="px-4 py-2 rounded-xl
                       bg-white/10 hover:bg-white/20
                       transition">
                Change Theme
            </button>

        </div>
    </nav>


    <!-- Main -->
    <main class="min-h-[85vh] flex items-center justify-center px-6">

        <section class="text-center max-w-4xl">

            <!-- Physics Symbol -->
            <div class="text-7xl mb-8 animate-float">
                ⚛️
            </div>

            <p class="text-blue-400 font-semibold
                      tracking-[0.3em] uppercase mb-4">
                Explore • Understand • Discover
            </p>

            <h1 class="text-5xl md:text-7xl
                       font-black tracking-tight
                       mb-6">

                Welcome to
                <span class="text-transparent bg-clip-text
                             bg-gradient-to-r
                             from-blue-400 to-purple-500">
                    Physics
                </span>

            </h1>

            <p class="text-slate-400 text-lg md:text-xl
                      leading-relaxed max-w-2xl mx-auto mb-10">

                Where mathematics meets reality,
                and curiosity becomes discovery.

            </p>


            <!-- Buttons -->
            <div class="flex flex-col sm:flex-row
                        justify-center gap-4">

                <button
                    onclick="showMessage()"
                    class="px-7 py-3 rounded-xl
                           bg-blue-600
                           hover:bg-blue-500
                           font-semibold
                           transition
                           shadow-lg shadow-blue-600/20">

                    Start Exploring 🚀

                </button>

                <button
                    onclick="showEquation()"
                    class="px-7 py-3 rounded-xl
                           border border-white/10
                           bg-white/5
                           hover:bg-white/10
                           transition">

                    Show Equation ∑

                </button>

            </div>


            <!-- Dynamic Message -->
            <div
                id="message"
                class="mt-8 text-blue-300
                       font-medium min-h-[30px]">
            </div>

        </section>

    </main>


    <!-- Footer -->
    <footer class="text-center text-slate-600 pb-6 text-sm">
        Physics is not just about equations — it's about understanding reality.
    </footer>


    <!-- JavaScript -->
    <script>

        function showMessage() {

            const message =
                document.getElementById("message");

            message.innerHTML =
                "🚀 Let the journey through physics begin!";

        }


        function showEquation() {

            const message =
                document.getElementById("message");

            message.innerHTML =
                "E = mc²";

        }


        let dark = true;

        document
            .getElementById("themeButton")
            .addEventListener("click", function () {

                const body = document.body;

                if (dark) {

                    body.classList.remove("bg-slate-950");
                    body.classList.add("bg-slate-100");

                    body.classList.remove("text-white");
                    body.classList.add("text-slate-900");

                    this.innerText = "Dark Mode 🌙";

                    dark = false;

                } else {

                    body.classList.remove("bg-slate-100");
                    body.classList.add("bg-slate-950");

                    body.classList.remove("text-slate-900");
                    body.classList.add("text-white");

                    this.innerText = "Change Theme";

                    dark = true;
                }

            });

    </script>

</body>
</html>
"""


@app.route("/")
def home():
    return render_template_string(HTML)


if __name__ == "__main__":

    # 0.0.0.0 membuat Flask menerima koneksi
    # dari device lain di jaringan yang sama.
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )
