"""مولّد تلقائياً — مكتبة promptsmithv2 لـ APL.

مكتبة promptsmith للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية promptsmith، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PROMPTSMITHV2_FUNCS = {
    "برومبتسميث_برومبت_برومبت": "promptsmith.prompt.Prompt",
    "برومبتسميث_برومبت_برومبت_إلى_جسون": "promptsmith.prompt.Prompt.to_json",
    "برومبتسميث_برومبت_برومبت_إلى_قاموس": "promptsmith.prompt.Prompt.to_dict",
    "برومبتسميث_برومبت_برومبت_حدّث": "promptsmith.prompt.Prompt.update",
    "برومبتسميث_برومبت_برومبت_ريندير": "promptsmith.prompt.Prompt.render",
    "برومبتسميث_برومبت_برومبت_ريندير_خطأ": "promptsmith.prompt.PromptRenderError",
    "برومبتسميث_برومبت_برومبت_ريندير_ميساجيس": "promptsmith.prompt.Prompt.render_messages",
    "برومبتسميث_برومبت_برومبت_فاريابل": "promptsmith.prompt.PromptVariable",
    "برومبتسميث_برومبت_برومبت_فاريابل_إلى_قاموس": "promptsmith.prompt.PromptVariable.to_dict",
    "برومبتسميث_برومبت_برومبت_فاريابل_فروم_قاموس": "promptsmith.prompt.PromptVariable.from_dict",
    "برومبتسميث_برومبت_برومبت_فاريابل_كاست": "promptsmith.prompt.PromptVariable.cast",
    "برومبتسميث_برومبت_برومبت_فاليدات": "promptsmith.prompt.Prompt.validate",
    "برومبتسميث_برومبت_برومبت_فروم_جسون": "promptsmith.prompt.Prompt.from_json",
    "برومبتسميث_برومبت_برومبت_فروم_قاموس": "promptsmith.prompt.Prompt.from_dict",
    "برومبتسميث_ديف_ديف_برومبتس": "promptsmith.diff.diff_prompts",
    "برومبتسميث_ريجيستري_AB_نتيجة": "promptsmith.registry.ABResult",
    "برومبتسميث_ريجيستري_AB_نتيجة_برينت_كومباريسون": "promptsmith.registry.ABResult.print_comparison",
    "برومبتسميث_ريجيستري_برومبت_ريجيستري": "promptsmith.registry.PromptRegistry",
    "برومبتسميث_ريجيستري_برومبت_ريجيستري_اب_تيست": "promptsmith.registry.PromptRegistry.ab_test",
    "برومبتسميث_ريجيستري_برومبت_ريجيستري_اب_هيستوري": "promptsmith.registry.PromptRegistry.ab_history",
    "برومبتسميث_ريجيستري_برومبت_ريجيستري_احذف": "promptsmith.registry.PromptRegistry.delete",
    "برومبتسميث_ريجيستري_برومبت_ريجيستري_برينت_سوماري": "promptsmith.registry.PromptRegistry.print_summary",
    "برومبتسميث_ريجيستري_برومبت_ريجيستري_حمّل": "promptsmith.registry.PromptRegistry.load",
    "برومبتسميث_ريجيستري_برومبت_ريجيستري_ديف": "promptsmith.registry.PromptRegistry.diff",
    "برومبتسميث_ريجيستري_برومبت_ريجيستري_ساف": "promptsmith.registry.PromptRegistry.save",
    "برومبتسميث_ريجيستري_برومبت_ريجيستري_قائمة": "promptsmith.registry.PromptRegistry.list",
    "برومبتسميث_ريجيستري_برومبت_ريجيستري_ناميس": "promptsmith.registry.PromptRegistry.names",
    "برومبتسميث_ريجيستري_برومبت_ريجيستري_هيستوري": "promptsmith.registry.PromptRegistry.history",
    "برومبتسميث_ريجيستري_برومبت_ريجيستري_يكسبورت_كل": "promptsmith.registry.PromptRegistry.export_all",
}

PROMPTSMITHV2_CONSTS = {
    "برومبتسميث_ديف_TYPE_تشيكينج": "promptsmith.diff.TYPE_CHECKING",
}

IMPORT_MODULES = ['promptsmith', 'promptsmith.diff', 'promptsmith.prompt', 'promptsmith.registry']
IMPORT_CHECK = r"(?<![\w.])(?:promptsmith)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PROMPTSMITHV2_HELP = [
    "# promptsmithv2 - مكتبة promptsmith للغة APL",
]

_PROMPTSMITHV2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _promptsmithv2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PROMPTSMITHV2_CONSTS:
        return PROMPTSMITHV2_CONSTS[word]
    if word in PROMPTSMITHV2_FUNCS:
        return PROMPTSMITHV2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PROMPTSMITHV2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PROMPTSMITHV2_TOKEN.sub(_promptsmithv2_replace, text)
