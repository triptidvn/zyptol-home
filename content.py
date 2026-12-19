"""Website copy that repeats (products, values, enquiry types).

Keep product text to purpose and use. Prices, pack sizes, ingredients, certifications
and performance claims must only be added once Zyptol has confirmed them.
"""

PRODUCTS = [
    {
        "slug": "natural-floor-cleaner",
        "name": "Natural Floor Cleaner",
        "short": "Floor Cleaner",
        "intro": "For the floors that see everything: school shoes, spilled chai and bare feet on a Sunday morning.",
        "use": "Everyday floor cleaning and home hygiene",
        "image": "products/natural-floor-cleaner",
        "alt": "Illustrative sage green Zyptol Homes Natural Floor Cleaner bottle standing on a sunlit herringbone wood floor",
    },
    {
        "slug": "natural-toilet-cleaner",
        "name": "Natural Toilet Cleaner",
        "short": "Toilet Cleaner",
        "intro": "For the job nobody loves and every home needs, as part of the regular bathroom routine.",
        "use": "Everyday toilet-cleaning requirements",
        "image": "products/natural-toilet-cleaner",
        "alt": "Illustrative forest green Zyptol Homes Natural Toilet Cleaner bottle with an angled neck in a bright tiled bathroom",
    },
    {
        "slug": "natural-dishwash-liquid",
        "name": "Natural Dishwash Liquid",
        "short": "Dishwash Liquid",
        "intro": "Kept beside the sink for breakfast plates, dinner pans and everything in between.",
        "use": "Everyday dishwashing and kitchen cleaning",
        "image": "products/natural-dishwash-liquid",
        "alt": "Illustrative leaf green Zyptol Homes Natural Dishwash Liquid bottle on a kitchen counter beside stacked plates",
    },
    {
        "slug": "natural-glass-cleaner",
        "name": "Natural Glass Cleaner",
        "short": "Glass Cleaner",
        "intro": "For the surfaces that bring the light in, from the bathroom mirror to the balcony door.",
        "use": "Glass surfaces, mirrors and windows",
        "image": "products/natural-glass-cleaner",
        "alt": "Illustrative clear Zyptol Homes Natural Glass Cleaner spray bottle on an oak sill in front of a bright window",
    },
    {
        "slug": "natural-hand-wash",
        "name": "Natural Hand Wash",
        "short": "Hand Wash",
        "intro": "Kept by the basin for before meals, after play and every time you come home.",
        "use": "Everyday handwashing and personal hygiene",
        "image": "products/natural-hand-wash",
        "alt": "Illustrative beige Zyptol Homes Natural Hand Wash pump bottle beside a stone washbasin and folded towels",
    },
]

VALUES = [
    ("Cleanliness", "A clean home is where comfort starts. It is the reason each product exists."),
    ("Responsibility", "We think about the choices behind a product, and speak about them plainly."),
    ("Convenience", "Five products, each with one clear job. Nothing to decode under the sink."),
    ("Nature-inspired living", "Nature guides our direction, our colours and the way we want a home to feel."),
    ("Customer satisfaction", "Ask us what you like on WhatsApp, then decide in your own time."),
    ("Modern home care", "Practical products for the way homes work today."),
]

BUSINESS_SEGMENTS = [
    ("Offices", "Shared desks, pantries and washrooms"),
    ("Hotels", "Guest rooms, lobbies and housekeeping"),
    ("Restaurants", "Kitchens, dining areas and hand-wash points"),
    ("Institutions", "Schools, clinics and public facilities"),
    ("Commercial spaces", "Shops, studios and managed buildings"),
]

MESSAGES = {
    "product": "Hello Zyptol Home! I am interested in pre-booking your {name}. Please share more details about the product and availability.",
    "prebook": "Hello Zyptol Home! I would like to pre-book from your launch range. Please share more details about the products and availability.",
    "range": "Hello Zyptol Home! I am interested in pre-booking all five launch products: {names}. Please share more details about the products and availability.",
    "general": "Hello Zyptol Home! I have a question about your brand and products.",
    "business": "Hello Zyptol Home! I have a business enquiry about bulk or commercial supply. Please share more details about your products and availability.",
    "partnership": "Hello Zyptol Home! My brand is interested in advertising on your product packaging. Please share more details about partnership opportunities.",
}
