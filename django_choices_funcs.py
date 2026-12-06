"""مولّد تلقائياً — مكتبة django_choices لـ APL.

مكتبة djchoices للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية djchoices، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_CHOICES_FUNCS = {
    "دجتشويسيس_تشويسيس_اتريبوتيس": "djchoices.choices.Attributes",
    "دجتشويسيس_تشويسيس_تشويسيس_فاليداتور": "djchoices.choices.ChoicesValidator",
    "دجتشويسيس_تشويسيس_تشويسيس_فاليداتور_ديكونستروكت": "djchoices.choices.ChoicesValidator.deconstruct",
    "دجتشويسيس_تشويسيس_تشويك_عنصر": "djchoices.choices.ChoiceItem",
    "دجتشويسيس_تشويسيس_دجانجو_تشويسيس": "djchoices.choices.DjangoChoices",
    "دجتشويسيس_تشويسيس_دجانجو_تشويسيس_اتريبوتيس": "djchoices.choices.DjangoChoices.attributes",
    "دجتشويسيس_تشويسيس_دجانجو_تشويسيس_تشويسيس": "djchoices.choices.DjangoChoices.choices",
    "دجتشويسيس_تشويسيس_دجانجو_تشويسيس_جلب_تشويك": "djchoices.choices.DjangoChoices.get_choice",
    "دجتشويسيس_تشويسيس_دجانجو_تشويسيس_جلب_وردير_يكسبريسيون": "djchoices.choices.DjangoChoices.get_order_expression",
    "دجتشويسيس_تشويسيس_دجانجو_تشويسيس_ميتا": "djchoices.choices.DjangoChoicesMeta",
    "دجتشويسيس_تشويسيس_ستاتيك_بروب": "djchoices.choices.StaticProp",
    "دجتشويسيس_تشويسيس_لابيلس": "djchoices.choices.Labels",
    "دجتشويسيس_ماناجيمينت_كوماندس_جينيرات_ناتيف_دجانجو_تشويسيس_تكرار_دجانجو_تشويسيس": "djchoices.management.commands.generate_native_django_choices.iter_django_choices",
    "دجتشويسيس_ماناجيمينت_كوماندس_جينيرات_ناتيف_دجانجو_تشويسيس_جلب_سوبكلاسيس": "djchoices.management.commands.generate_native_django_choices.get_subclasses",
    "دجتشويسيس_ماناجيمينت_كوماندس_جينيرات_ناتيف_دجانجو_تشويسيس_كوماند": "djchoices.management.commands.generate_native_django_choices.Command",
    "دجتشويسيس_ماناجيمينت_كوماندس_جينيرات_ناتيف_دجانجو_تشويسيس_كوماند_أضف_ارجومينتس": "djchoices.management.commands.generate_native_django_choices.Command.add_arguments",
    "دجتشويسيس_ماناجيمينت_كوماندس_جينيرات_ناتيف_دجانجو_تشويسيس_كوماند_هاندل": "djchoices.management.commands.generate_native_django_choices.Command.handle",
}

DJANGO_CHOICES_CONSTS = {
}

IMPORT_MODULES = ['djchoices', 'djchoices.choices', 'djchoices.management.commands.generate_native_django_choices']
IMPORT_CHECK = r"(?<![\w.])(?:djchoices)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_CHOICES_HELP = [
    "# django_choices - مكتبة djchoices للغة APL",
]

_DJANGO_CHOICES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_choices_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_CHOICES_CONSTS:
        return DJANGO_CHOICES_CONSTS[word]
    if word in DJANGO_CHOICES_FUNCS:
        return DJANGO_CHOICES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_CHOICES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_CHOICES_TOKEN.sub(_django_choices_replace, text)
