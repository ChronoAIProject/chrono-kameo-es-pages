from html.parser import HTMLParser
from unittest import TestCase, main

from pages.chrono import project_pages


class LanguageDisclosure(HTMLParser):
    def __init__(self):
        super().__init__()
        self.menus = []
        self.menu = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "details" and attrs.get("class") == "project-languages":
            self.menu = {}
            self.menus.append(self.menu)
        elif self.menu is not None and tag == "a":
            self.menu[attrs["data-lang-set"]] = (
                attrs["href"], attrs["hreflang"], attrs.get("aria-current")
            )

    def handle_endtag(self, tag):
        if tag == "details":
            self.menu = None


class LanguageMenuTest(TestCase):
    def render(self, source, lang, routes):
        output = project_pages.render(
            project_pages.LAYER / source, routes[lang], lang, True, routes,
            {"home": f"{lang}/project/", "guide": f"{lang}/project/guide/",
             "catalogue": f"{lang}/", "theme": "site-theme.css",
             "layout": "styles/guide.css"},
        )
        parser = LanguageDisclosure()
        parser.feed(output)
        return parser.menus

    def test_guide_links_to_the_other_edition_and_marks_current(self):
        routes = {"en": "en/project/guide/", "zh": "zh/project/guide/"}
        for lang, source, links in (
            ("en", "public/guide/index.html",
             {"en": ("./", "en", "page"), "zh": ("../../../zh/project/guide/", "zh-CN", None)}),
            ("zh", "locales/zh/guide.html",
             {"en": ("../../../en/project/guide/", "en", None), "zh": ("./", "zh-CN", "page")}),
        ):
            with self.subTest(lang=lang):
                self.assertEqual(self.render(source, lang, routes), [links])

    def test_single_language_has_no_menu(self):
        self.assertEqual(self.render("home.html", "en", {"en": "en/project/"}), [])
        self.assertEqual(self.render("locales/zh/home.html", "zh", {"zh": "zh/project/"}), [])


if __name__ == "__main__":
    main()
