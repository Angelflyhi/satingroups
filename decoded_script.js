
        (function() {
            function replaceText(text) {
                if (typeof text !== 'string') return text;
                return text
                    .replace(/Dermatologists?/gi, 'Stylist')
                    .replace(/Dermatology/gi, 'Beauty and Fashion')
                    .replace(/Dermato/gi, 'Satin Groups')
                    .replace(/Healthy, confident skin starts here/gi, 'Satin Groups: Cosmetics, Beauty, Fashion & Salon')
                    .replace(/Our treatments/gi, 'Our Divisions')
                    .replace(/Acne &amp; skin health/gi, 'Satin Cosmetics')
                    .replace(/Acne & skin health/gi, 'Satin Cosmetics')
                    .replace(/Botox &amp; fillers/gi, 'Satin Beauty and Fashion (Academy)')
                    .replace(/Botox & fillers/gi, 'Satin Beauty and Fashion (Academy)')
                    .replace(/Laser treatments/gi, 'Satin Salon')
                    .replace(/Anti-aging solutions/gi, '6 Convenient Locations')
                    .replace(/Dr\. Sarah Mitchell/gi, 'Welcome to Satin Groups')
                    .replace(/A clinic committed/gi, 'A Brand Committed to Excellence')
                    .replace(/Care that puts your child first/gi, 'Premium Services Across All Locations')
                    .replace(/Real results, real patients/gi, 'Visit Us at Our Locations')
                    .replace(/Advanced dermatology and modern aesthetic treatments designed to enhance your natural beauty and boost your confidence\./gi, 'Satin Groups offers premium services across Satin Cosmetics, Satin Beauty and Fashion (Academy), and Satin Salon.')
                    .replace(/Personalized dermatology care for acne, pigmentation, and long-term skin vitality\./gi, 'a shop where you get curated variety of local and classy as well as luxury and trending products you can come offline and request to order something if it isnt available.')
                    .replace(/Smooth out fine lines and restore youthful volume with expert injectable treatments\./gi, 'details and syllabus coming soon')
                    .replace(/Targeted laser therapies for hair removal, skin resurfacing, and redness reduction\./gi, 'details coming soon')
                    .replace(/Comprehensive solutions to reverse signs of aging and maintain a radiant glow\./gi, 'Find us at one of our 6 locations tailored to serve your beauty needs.')
                    .replace(/Designed by Webestica, Powered by Framer/gi, 'Designed for Satin Groups')
                    .replace(/Designed by Webestica/gi, 'Designed for Satin Groups')
                    .replace(/Powered by Framer/gi, '')
                    .replace(/Designed by /g, 'Designed for ')
                    .replace(/Webestica/gi, 'Satin Groups')
                    .replace(/, Powered by /g, '')
                    .replace(/^Framer$/g, '')
                    .replace(/86\+ Reviews from clients/gi, 'Review now!')
                    .replace(/\d+\+?\s*Reviews?[^\<]*/gi, 'Review now!')
                    .replace(/4\.\d\/5/gi, 'Review now!')
                    .replace(/Chemical Peels/gi, '')
                    .replace(/Skin Rejuvenation/gi, '')
                    .replace(/Aging Solutions/gi, '')
                    .replace(/Pigmentation Care/gi, '')
                    .replace(/Scar Reduction/gi, '')
                    .replace(/Hair Loss Treatment/gi, '')
                    .replace(/PRP Therapy/gi, '')
                    .replace(/Hydrafacial/gi, '')
                    .replace(/Microneedling/gi, '')
                    .replace(/Skin Brightening/gi, '')
                    .replace(/Sun Damage Repair/gi, '')
                    .replace(/Book Appointment/gi, 'Contact Us')
                    .replace(/Book a Session/gi, 'Contact Us')
                    .replace(/Book an appointment/gi, 'Contact Us')
                    .replace(/Request an appointment/gi, 'Contact Us')
                    .replace(/Appointment/gi, 'Contact')
                    .replace(/Session/gi, 'Contact')
                    .replace(/\blaser\b/gi, '')
                    .replace(/treatments/gi, 'services')
                    .replace(/treatment/gi, 'service')
                    .replace(/123 Medical Plaza, Suite 200/gi, 'Shop No 50, Arihant Market, Ostwal Empire')
                    .replace(/New York, NY 10001/gi, 'Tarapur Road, Boisar West, 401501')
                    .replace(/\+1 \(555\) 123-4567/g, '9021839431')
                    .replace(/example@gmail\.com/gi, 'satincosmetics.contact@gmail.com')
                    .replace(/FDA Approved/gi, '')
                    .replace(/Board Certified/gi, '')
                    .replace(/About/gi, 'Our Divisions')
                    .replace(/Services/gi, 'Locations')
                    .replace(/Contact/gi, 'Get in Touch')
                    .replace(/Aesthetic/gi, 'Cosmetic')
                    .replace(/Clinic/gi, 'Group')
                    .replace(/Patients/gi, 'Clients')
                    .replace(/Patient/gi, 'Client');
            }

            function replaceHref(val) {
                if (typeof val === 'string') {
                    if (val.includes('example@gmail.com')) return val.replace('example@gmail.com', 'satincosmetics.contact@gmail.com');
                    if (val.includes('+1 (555) 123-4567')) return val.replace('+1 (555) 123-4567', '9021839431');
                    if (val.includes('+1%20(555)%20123-4567')) return val.replace('+1%20(555)%20123-4567', '9021839431');
                    if (val.includes('google.com/maps') || val.includes('maps.google.com')) return 'https://www.google.com/maps/search/Shop+No+50,+Arihant+Market,+Ostwal+Empire,+Tarapur+Road,+Boisar+West,+401501';
                }
                return val;
            }

            const originalTextContent = Object.getOwnPropertyDescriptor(Node.prototype, 'textContent');
            if (originalTextContent && originalTextContent.set) {
                Object.defineProperty(Node.prototype, 'textContent', {
                    get: originalTextContent.get,
                    set: function(val) { originalTextContent.set.call(this, replaceText(val)); }
                });
            }

            const originalNodeValue = Object.getOwnPropertyDescriptor(CharacterData.prototype, 'nodeValue');
            if (originalNodeValue && originalNodeValue.set) {
                Object.defineProperty(CharacterData.prototype, 'nodeValue', {
                    get: originalNodeValue.get,
                    set: function(val) { originalNodeValue.set.call(this, replaceText(val)); }
                });
            }
            
            const originalCreateTextNode = document.createTextNode;
            document.createTextNode = function(data) {
                return originalCreateTextNode.call(document, replaceText(data));
            };
            
            const originalSetAttribute = Element.prototype.setAttribute;
            Element.prototype.setAttribute = function(name, value) {
                if (name === 'src' && typeof value === 'string' && value.includes('lYzB9UOrA0jSGK5Bjz1ao7IsH60.svg')) {
                    value = 'data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxMzYiIGhlaWdodD0iMjUiIHZpZXdCb3g9IjAgMCAxMzYgMjUiPjx0ZXh0IHg9IjAiIHk9IjIwIiBmb250LWZhbWlseT0iQXJpYWwsIHNhbnMtc2VyaWYiIGZvbnQtd2VpZ2h0PSJib2xkIiBmb250LXNpemU9IjE4IiBmaWxsPSIjYzBjMGMwIj5TYXRpbiBHcm91cHM8L3RleHQ+PC9zdmc+';
                }
                if (name === 'href') {
                    value = replaceHref(value);
                }
                return originalSetAttribute.call(this, name, value);
            };
            
            const originalSrc = Object.getOwnPropertyDescriptor(HTMLImageElement.prototype, 'src');
            if (originalSrc && originalSrc.set) {
                Object.defineProperty(HTMLImageElement.prototype, 'src', {
                    get: originalSrc.get,
                    set: function(val) {
                        if (typeof val === 'string' && val.includes('lYzB9UOrA0jSGK5Bjz1ao7IsH60.svg')) {
                            val = 'data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxMzYiIGhlaWdodD0iMjUiIHZpZXdCb3g9IjAgMCAxMzYgMjUiPjx0ZXh0IHg9IjAiIHk9IjIwIiBmb250LWZhbWlseT0iQXJpYWwsIHNhbnMtc2VyaWYiIGZvbnQtd2VpZ2h0PSJib2xkIiBmb250LXNpemU9IjE4IiBmaWxsPSIjYzBjMGMwIj5TYXRpbiBHcm91cHM8L3RleHQ+PC9zdmc+';
                        }
                        originalSrc.set.call(this, val);
                    }
                });
            }

            const originalHref = Object.getOwnPropertyDescriptor(HTMLAnchorElement.prototype, 'href');
            if (originalHref && originalHref.set) {
                Object.defineProperty(HTMLAnchorElement.prototype, 'href', {
                    get: originalHref.get,
                    set: function(val) {
                        originalHref.set.call(this, replaceHref(val));
                    }
                });
            }
        })();
    