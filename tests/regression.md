# taihe 回归沉淀

## R1 冲突不静默
- **现象**：多源同键异值时 `merge()` 无调和子抛 `TaiheError`，detail 含「冲突现形」；同值不算冲突。
- **回归**：`test_conflict_without_resolver_rejected`、`test_same_value_no_conflict`；CLI self 第 3 项断言。
- **教训**：合并语义里最危险的是静默吞并——冲突必须现形，调和必须显式传入。

## R2 重登拒绝
- **现象**：`add_source` 对已登源重登时抛 `TaiheError`，原源映射不变。
- **回归**：`test_duplicate_source_rejected`；CLI self 隐含于第 1 项。
- **教训**：源账本只增不覆盖，换源须显式重建账本，杜绝隐式覆盖。

## R3 保合无失
- **现象**：`verify` 对丢键返回 FAIL（detail 含「丢失」），对值被改返回 FAIL（detail 含「与源不一致」）；正确合并结果返回 PASS 并报键数与冲突数。
- **回归**：`test_verify_detects_loss`、`test_verify_detects_tamper`、`test_verify_ok`；CLI self 第 6 项断言。
- **教训**：合并正确性断言从太和语义推导（合而不失其一、各值与源一致），不从实现反推。
