import re

def process_html(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        html = f.read()

    # 1. Replace Theme Colors (Black and Silver overrides)
    color_map = {
        # Backgrounds
        '#fdf7ef': '#0a0a0a',
        '#fffdf9': '#111111',
        '#f7ecdf': '#1a1a1a',
        # Accents (Browns -> Silvers)
        '#986a3e': '#c0c0c0',
        '#633b2c': '#8c8c8c',
        '#7a685d': '#a0a0a0',
        '#70441b': '#707070',
        # Transparent tokens
        '#986a3ecc': '#c0c0c0cc',
        '#986a3e80': '#c0c0c080',
        '#986a3e99': '#c0c0c099',
        '#986a3e1a': '#c0c0c01a',
        '#986a3e0f': '#c0c0c00f',
        '#633b2c1a': '#8c8c8c1a',
        '#633b2c80': '#8c8c8c80',
        # Text colors (Dark -> Light)
        '#101011': '#ffffff',
        '#2b2b2c': '#e0e0e0',
        '#606266': '#aaaaaa',
        '#261813': '#ffffff'
    }

    for old_color, new_color in color_map.items():
        html = html.replace(old_color, new_color)

    # 2. Update text & metadata
    html = html.replace('Dermato | Acne, Laser &amp; Anti-Aging Solutions Template', 'Satin Groups | Satin Cosmetics, Beauty, Fashion & Salon')
    html = html.replace('Advanced dermatology and aesthetic treatments for clear, healthy skin. Book a consultation with Dermato’s board-certified skin specialists today.', 'Welcome to Satin Groups. Premium services across Satin Cosmetics, Satin Beauty and Fashion Academy, and Satin Salon at 6 convenient locations.')
    html = html.replace('>Dermato<', '>Satin Groups<')
    html = html.replace('"Dermato"', '"Satin Groups"')

    # 3. Inject Locations UI
    # We will inject a custom Javascript and CSS block just before </body> that appends the locations section.
    locations_html = """
    <style>
        #satin-locations-section {
            background-color: #0a0a0a;
            color: #ffffff;
            padding: 80px 20px;
            font-family: 'Inter', sans-serif;
            text-align: center;
        }
        #satin-locations-section h2 {
            font-size: 36px;
            margin-bottom: 50px;
            color: #c0c0c0;
        }
        .satin-divisions {
            display: flex;
            flex-wrap: wrap;
            justify-content: center;
            gap: 40px;
            max-width: 1200px;
            margin: 0 auto;
        }
        .satin-division {
            flex: 1 1 300px;
            background: #111111;
            border: 1px solid #333333;
            border-radius: 12px;
            padding: 30px;
            box-shadow: 0 4px 20px rgba(0,0,0,0.5);
            transition: transform 0.3s;
        }
        .satin-division:hover {
            transform: translateY(-5px);
            border-color: #c0c0c0;
        }
        .satin-division h3 {
            font-size: 24px;
            color: #c0c0c0;
            margin-bottom: 20px;
            border-bottom: 1px solid #333333;
            padding-bottom: 10px;
        }
        .satin-location {
            margin-bottom: 20px;
            text-align: left;
        }
        .satin-location h4 {
            font-size: 18px;
            color: #ffffff;
            margin-bottom: 8px;
        }
        .satin-location p {
            font-size: 14px;
            color: #aaaaaa;
            line-height: 1.5;
        }
    </style>
    <section id="satin-locations-section">
        <h2>Our Divisions & Locations</h2>
        <div class="satin-divisions">
            <!-- Division 1 -->
            <div class="satin-division">
                <h3>Satin Cosmetics</h3>
                <div class="satin-location">
                    <h4>Location 1</h4>
                    <p>[Street Address Placeholder]<br>[City, State, Zip]<br>Phone: (123) 456-7890</p>
                </div>
                <div class="satin-location">
                    <h4>Location 2</h4>
                    <p>[Street Address Placeholder]<br>[City, State, Zip]<br>Phone: (123) 456-7891</p>
                </div>
            </div>
            <!-- Division 2 -->
            <div class="satin-division">
                <h3>Satin Beauty & Fashion (Academy)</h3>
                <div class="satin-location">
                    <h4>Location 3</h4>
                    <p>[Street Address Placeholder]<br>[City, State, Zip]<br>Phone: (123) 456-7892</p>
                </div>
                <div class="satin-location">
                    <h4>Location 4</h4>
                    <p>[Street Address Placeholder]<br>[City, State, Zip]<br>Phone: (123) 456-7893</p>
                </div>
            </div>
            <!-- Division 3 -->
            <div class="satin-division">
                <h3>Satin Salon</h3>
                <div class="satin-location">
                    <h4>Location 5</h4>
                    <p>[Street Address Placeholder]<br>[City, State, Zip]<br>Phone: (123) 456-7894</p>
                </div>
                <div class="satin-location">
                    <h4>Location 6</h4>
                    <p>[Street Address Placeholder]<br>[City, State, Zip]<br>Phone: (123) 456-7895</p>
                </div>
            </div>
        </div>
    </section>
    <script>
        // Inject the locations section near the bottom of the page content
        document.addEventListener('DOMContentLoaded', () => {
            const container = document.querySelector('#main') || document.body;
            const locationsSection = document.getElementById('satin-locations-section');
            if(container && locationsSection) {
                // Try to find the footer to insert before it
                const footer = document.querySelector('footer') || document.querySelector('[data-framer-name="Footer"]');
                if (footer) {
                    footer.parentNode.insertBefore(locationsSection, footer);
                } else {
                    container.appendChild(locationsSection);
                }
            }
        });
    </script>
    """

    html = html.replace('</body>', locations_html + '\n</body>')

    # Save
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(html)
    print("Successfully processed index.html")

if __name__ == '__main__':
    process_html('index.html')