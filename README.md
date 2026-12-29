Last updated: 2026-12-08

# مكتبة promptsmithv2 للغة APL

مكتبة promptsmith للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `promptsmith`.

## التثبيت

```
عمار مكتبة تحميل promptsmithv2
```

أو من داخل مشروعك:

```apl
استورد promptsmith
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `promptsmith`، فلازم تكون متسطبة:

```
pip install promptsmithv2
```

## الكلمات اللي بتضيفها

**30 عنصراً عربياً** (الدوال: 29، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `برومبتسميث_برومبت_برومبت` | `promptsmith.prompt.Prompt` | دالة |
| `برومبتسميث_برومبت_برومبت_إلى_جسون` | `promptsmith.prompt.Prompt.to_json` | دالة |
| `برومبتسميث_برومبت_برومبت_إلى_قاموس` | `promptsmith.prompt.Prompt.to_dict` | دالة |
| `برومبتسميث_برومبت_برومبت_حدّث` | `promptsmith.prompt.Prompt.update` | دالة |
| `برومبتسميث_برومبت_برومبت_ريندير` | `promptsmith.prompt.Prompt.render` | دالة |
| `برومبتسميث_برومبت_برومبت_ريندير_خطأ` | `promptsmith.prompt.PromptRenderError` | دالة |
| `برومبتسميث_برومبت_برومبت_ريندير_ميساجيس` | `promptsmith.prompt.Prompt.render_messages` | دالة |
| `برومبتسميث_برومبت_برومبت_فاريابل` | `promptsmith.prompt.PromptVariable` | دالة |
| `برومبتسميث_برومبت_برومبت_فاريابل_إلى_قاموس` | `promptsmith.prompt.PromptVariable.to_dict` | دالة |
| `برومبتسميث_برومبت_برومبت_فاريابل_فروم_قاموس` | `promptsmith.prompt.PromptVariable.from_dict` | دالة |
| `برومبتسميث_برومبت_برومبت_فاريابل_كاست` | `promptsmith.prompt.PromptVariable.cast` | دالة |
| `برومبتسميث_برومبت_برومبت_فاليدات` | `promptsmith.prompt.Prompt.validate` | دالة |
| `برومبتسميث_برومبت_برومبت_فروم_جسون` | `promptsmith.prompt.Prompt.from_json` | دالة |
| `برومبتسميث_برومبت_برومبت_فروم_قاموس` | `promptsmith.prompt.Prompt.from_dict` | دالة |
| `برومبتسميث_ديف_ديف_برومبتس` | `promptsmith.diff.diff_prompts` | دالة |
| `برومبتسميث_ريجيستري_AB_نتيجة` | `promptsmith.registry.ABResult` | دالة |
| `برومبتسميث_ريجيستري_AB_نتيجة_برينت_كومباريسون` | `promptsmith.registry.ABResult.print_comparison` | دالة |
| `برومبتسميث_ريجيستري_برومبت_ريجيستري` | `promptsmith.registry.PromptRegistry` | دالة |
| `برومبتسميث_ريجيستري_برومبت_ريجيستري_اب_تيست` | `promptsmith.registry.PromptRegistry.ab_test` | دالة |
| `برومبتسميث_ريجيستري_برومبت_ريجيستري_اب_هيستوري` | `promptsmith.registry.PromptRegistry.ab_history` | دالة |
| `برومبتسميث_ريجيستري_برومبت_ريجيستري_احذف` | `promptsmith.registry.PromptRegistry.delete` | دالة |
| `برومبتسميث_ريجيستري_برومبت_ريجيستري_برينت_سوماري` | `promptsmith.registry.PromptRegistry.print_summary` | دالة |
| `برومبتسميث_ريجيستري_برومبت_ريجيستري_حمّل` | `promptsmith.registry.PromptRegistry.load` | دالة |
| `برومبتسميث_ريجيستري_برومبت_ريجيستري_ديف` | `promptsmith.registry.PromptRegistry.diff` | دالة |
| `برومبتسميث_ريجيستري_برومبت_ريجيستري_ساف` | `promptsmith.registry.PromptRegistry.save` | دالة |
| `برومبتسميث_ريجيستري_برومبت_ريجيستري_قائمة` | `promptsmith.registry.PromptRegistry.list` | دالة |
| `برومبتسميث_ريجيستري_برومبت_ريجيستري_ناميس` | `promptsmith.registry.PromptRegistry.names` | دالة |
| `برومبتسميث_ريجيستري_برومبت_ريجيستري_هيستوري` | `promptsmith.registry.PromptRegistry.history` | دالة |
| `برومبتسميث_ريجيستري_برومبت_ريجيستري_يكسبورت_كل` | `promptsmith.registry.PromptRegistry.export_all` | دالة |
| `برومبتسميث_ديف_TYPE_تشيكينج` | `promptsmith.diff.TYPE_CHECKING` | ثابت |
