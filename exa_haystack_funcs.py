"""مولّد تلقائياً — مكتبة exa_haystack لـ APL.

مكتبة haystack_integrations للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية haystack_integrations، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EXA_HAYSTACK_FUNCS = {
    "هيستاك_ينتيجراتيونس_كومبونينتس_ويبسيرتش_يكسا_انسوير_يكسا_انسوير": "haystack_integrations.components.websearch.exa.answer.ExaAnswer",
    "هيستاك_ينتيجراتيونس_كومبونينتس_ويبسيرتش_يكسا_انسوير_يكسا_انسوير_إلى_قاموس": "haystack_integrations.components.websearch.exa.answer.ExaAnswer.to_dict",
    "هيستاك_ينتيجراتيونس_كومبونينتس_ويبسيرتش_يكسا_انسوير_يكسا_انسوير_شغّل": "haystack_integrations.components.websearch.exa.answer.ExaAnswer.run",
    "هيستاك_ينتيجراتيونس_كومبونينتس_ويبسيرتش_يكسا_انسوير_يكسا_انسوير_فروم_قاموس": "haystack_integrations.components.websearch.exa.answer.ExaAnswer.from_dict",
    "هيستاك_ينتيجراتيونس_كومبونينتس_ويبسيرتش_يكسا_انسوير_يكسا_تدفق_انسوير": "haystack_integrations.components.websearch.exa.answer.ExaStreamAnswer",
    "هيستاك_ينتيجراتيونس_كومبونينتس_ويبسيرتش_يكسا_انسوير_يكسا_تدفق_انسوير_إلى_قاموس": "haystack_integrations.components.websearch.exa.answer.ExaStreamAnswer.to_dict",
    "هيستاك_ينتيجراتيونس_كومبونينتس_ويبسيرتش_يكسا_انسوير_يكسا_تدفق_انسوير_شغّل": "haystack_integrations.components.websearch.exa.answer.ExaStreamAnswer.run",
    "هيستاك_ينتيجراتيونس_كومبونينتس_ويبسيرتش_يكسا_انسوير_يكسا_تدفق_انسوير_فروم_قاموس": "haystack_integrations.components.websearch.exa.answer.ExaStreamAnswer.from_dict",
    "هيستاك_ينتيجراتيونس_كومبونينتس_ويبسيرتش_يكسا_جد_سيميلار_يكسا_جد_سيميلار": "haystack_integrations.components.websearch.exa.find_similar.ExaFindSimilar",
    "هيستاك_ينتيجراتيونس_كومبونينتس_ويبسيرتش_يكسا_جد_سيميلار_يكسا_جد_سيميلار_إلى_قاموس": "haystack_integrations.components.websearch.exa.find_similar.ExaFindSimilar.to_dict",
    "هيستاك_ينتيجراتيونس_كومبونينتس_ويبسيرتش_يكسا_جد_سيميلار_يكسا_جد_سيميلار_شغّل": "haystack_integrations.components.websearch.exa.find_similar.ExaFindSimilar.run",
    "هيستاك_ينتيجراتيونس_كومبونينتس_ويبسيرتش_يكسا_جد_سيميلار_يكسا_جد_سيميلار_فروم_قاموس": "haystack_integrations.components.websearch.exa.find_similar.ExaFindSimilar.from_dict",
    "هيستاك_ينتيجراتيونس_كومبونينتس_ويبسيرتش_يكسا_ريسيرتش_يكسا_ريسيرتش": "haystack_integrations.components.websearch.exa.research.ExaResearch",
    "هيستاك_ينتيجراتيونس_كومبونينتس_ويبسيرتش_يكسا_ريسيرتش_يكسا_ريسيرتش_إلى_قاموس": "haystack_integrations.components.websearch.exa.research.ExaResearch.to_dict",
    "هيستاك_ينتيجراتيونس_كومبونينتس_ويبسيرتش_يكسا_ريسيرتش_يكسا_ريسيرتش_شغّل": "haystack_integrations.components.websearch.exa.research.ExaResearch.run",
    "هيستاك_ينتيجراتيونس_كومبونينتس_ويبسيرتش_يكسا_ريسيرتش_يكسا_ريسيرتش_فروم_قاموس": "haystack_integrations.components.websearch.exa.research.ExaResearch.from_dict",
    "هيستاك_ينتيجراتيونس_كومبونينتس_ويبسيرتش_يكسا_سيرتش_يكسا_ويب_سيرتش": "haystack_integrations.components.websearch.exa.search.ExaWebSearch",
    "هيستاك_ينتيجراتيونس_كومبونينتس_ويبسيرتش_يكسا_سيرتش_يكسا_ويب_سيرتش_إلى_قاموس": "haystack_integrations.components.websearch.exa.search.ExaWebSearch.to_dict",
    "هيستاك_ينتيجراتيونس_كومبونينتس_ويبسيرتش_يكسا_سيرتش_يكسا_ويب_سيرتش_شغّل": "haystack_integrations.components.websearch.exa.search.ExaWebSearch.run",
    "هيستاك_ينتيجراتيونس_كومبونينتس_ويبسيرتش_يكسا_سيرتش_يكسا_ويب_سيرتش_فروم_قاموس": "haystack_integrations.components.websearch.exa.search.ExaWebSearch.from_dict",
    "هيستاك_ينتيجراتيونس_كومبونينتس_ويبسيرتش_يكسا_كونتينتس_يكسا_كونتينتس": "haystack_integrations.components.websearch.exa.contents.ExaContents",
    "هيستاك_ينتيجراتيونس_كومبونينتس_ويبسيرتش_يكسا_كونتينتس_يكسا_كونتينتس_إلى_قاموس": "haystack_integrations.components.websearch.exa.contents.ExaContents.to_dict",
    "هيستاك_ينتيجراتيونس_كومبونينتس_ويبسيرتش_يكسا_كونتينتس_يكسا_كونتينتس_شغّل": "haystack_integrations.components.websearch.exa.contents.ExaContents.run",
    "هيستاك_ينتيجراتيونس_كومبونينتس_ويبسيرتش_يكسا_كونتينتس_يكسا_كونتينتس_فروم_قاموس": "haystack_integrations.components.websearch.exa.contents.ExaContents.from_dict",
    "هيستاك_ينتيجراتيونس_كومبونينتس_ويبسيرتش_يكسا_يرورس_يكسا_خطأ": "haystack_integrations.components.websearch.exa.errors.ExaError",
}

EXA_HAYSTACK_CONSTS = {
}

IMPORT_MODULES = ['haystack_integrations', 'haystack_integrations.components.websearch.exa.answer', 'haystack_integrations.components.websearch.exa.contents', 'haystack_integrations.components.websearch.exa.errors', 'haystack_integrations.components.websearch.exa.find_similar', 'haystack_integrations.components.websearch.exa.research', 'haystack_integrations.components.websearch.exa.search']
IMPORT_CHECK = r"(?<![\w.])(?:haystack_integrations)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EXA_HAYSTACK_HELP = [
    "# exa_haystack - مكتبة haystack_integrations للغة APL",
]

_EXA_HAYSTACK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _exa_haystack_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EXA_HAYSTACK_CONSTS:
        return EXA_HAYSTACK_CONSTS[word]
    if word in EXA_HAYSTACK_FUNCS:
        return EXA_HAYSTACK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EXA_HAYSTACK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EXA_HAYSTACK_TOKEN.sub(_exa_haystack_replace, text)
