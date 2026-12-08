# مكتبة ipydatagrid للغة APL

مكتبة ipydatagrid للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ipydatagrid`.

## التثبيت

```
عمار مكتبة تحميل ipydatagrid
```

أو من داخل مشروعك:

```apl
استورد ipydatagrid
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ipydatagrid`، فلازم تكون متسطبة:

```
pip install ipydatagrid
```

## الكلمات اللي بتضيفها

**29 عنصراً عربياً** (الدوال: 29، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يبيداتاجريد_داتاجريد_بيانات_جريد` | `ipydatagrid.datagrid.DataGrid` | دالة |
| `يبيداتاجريد_داتاجريد_بيانات_جريد_امسح_سيليكتيون` | `ipydatagrid.datagrid.DataGrid.clear_selection` | دالة |
| `يبيداتاجريد_داتاجريد_بيانات_جريد_ترانسفورم` | `ipydatagrid.datagrid.DataGrid.transform` | دالة |
| `يبيداتاجريد_داتاجريد_بيانات_جريد_جلب_داتافرام_فهرس` | `ipydatagrid.datagrid.DataGrid.get_dataframe_index` | دالة |
| `يبيداتاجريد_داتاجريد_بيانات_جريد_جلب_سيل_قيمة` | `ipydatagrid.datagrid.DataGrid.get_cell_value` | دالة |
| `يبيداتاجريد_داتاجريد_بيانات_جريد_جلب_سيل_قيمة_حسب_فهرس` | `ipydatagrid.datagrid.DataGrid.get_cell_value_by_index` | دالة |
| `يبيداتاجريد_داتاجريد_بيانات_جريد_جلب_فيسيبل_بيانات` | `ipydatagrid.datagrid.DataGrid.get_visible_data` | دالة |
| `يبيداتاجريد_داتاجريد_بيانات_جريد_جينيرات_بيانات_وبجيكت` | `ipydatagrid.datagrid.DataGrid.generate_data_object` | دالة |
| `يبيداتاجريد_داتاجريد_بيانات_جريد_ريفيرت` | `ipydatagrid.datagrid.DataGrid.revert` | دالة |
| `يبيداتاجريد_داتاجريد_بيانات_جريد_سيليكت` | `ipydatagrid.datagrid.DataGrid.select` | دالة |
| `يبيداتاجريد_داتاجريد_بيانات_جريد_ضبط_رو_قيمة` | `ipydatagrid.datagrid.DataGrid.set_row_value` | دالة |
| `يبيداتاجريد_داتاجريد_بيانات_جريد_ضبط_سيل_قيمة` | `ipydatagrid.datagrid.DataGrid.set_cell_value` | دالة |
| `يبيداتاجريد_داتاجريد_بيانات_جريد_ضبط_سيل_قيمة_حسب_فهرس` | `ipydatagrid.datagrid.DataGrid.set_cell_value_by_index` | دالة |
| `يبيداتاجريد_داتاجريد_بيانات_جريد_عند_سيل_تشانج` | `ipydatagrid.datagrid.DataGrid.on_cell_change` | دالة |
| `يبيداتاجريد_داتاجريد_بيانات_جريد_عند_سيل_كليك` | `ipydatagrid.datagrid.DataGrid.on_cell_click` | دالة |
| `يبيداتاجريد_داتاجريد_ستريمينج_بيانات_جريد` | `ipydatagrid.datagrid.StreamingDataGrid` | دالة |
| `يبيداتاجريد_داتاجريد_ستريمينج_بيانات_جريد_تيك` | `ipydatagrid.datagrid.StreamingDataGrid.tick` | دالة |
| `يبيداتاجريد_داتاجريد_سيليكتيون_مكرر` | `ipydatagrid.datagrid.SelectionIterator` | دالة |
| `يبيداتاجريد_داتاجريد_سيليكتيون_هيلبير` | `ipydatagrid.datagrid.SelectionHelper` | دالة |
| `يبيداتاجريد_داتاجريد_سيليكتيون_هيلبير_كل` | `ipydatagrid.datagrid.SelectionHelper.all` | دالة |
| `يبيداتاجريد_داتاجريد_سيليكتيون_هيلبير_كل_قيم` | `ipydatagrid.datagrid.SelectionHelper.all_values` | دالة |
| `يبيداتاجريد_سيلرينديرير_بار_رينديرير` | `ipydatagrid.cellrenderer.BarRenderer` | دالة |
| `يبيداتاجريد_سيلرينديرير_سيل_رينديرير` | `ipydatagrid.cellrenderer.CellRenderer` | دالة |
| `يبيداتاجريد_سيلرينديرير_فيجا_يكسبر` | `ipydatagrid.cellrenderer.VegaExpr` | دالة |
| `يبيداتاجريد_سيلرينديرير_نص_رينديرير` | `ipydatagrid.cellrenderer.TextRenderer` | دالة |
| `يبيداتاجريد_سيلرينديرير_هتمل_رينديرير` | `ipydatagrid.cellrenderer.HtmlRenderer` | دالة |
| `يبيداتاجريد_سيلرينديرير_هيبيرلينك_رينديرير` | `ipydatagrid.cellrenderer.HyperlinkRenderer` | دالة |
| `يبيداتاجريد_سيلرينديرير_يكسبر` | `ipydatagrid.cellrenderer.Expr` | دالة |
| `يبيداتاجريد_سيلرينديرير_يماج_رينديرير` | `ipydatagrid.cellrenderer.ImageRenderer` | دالة |
