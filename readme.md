1.从swagger.json文档生成模型定义和接口定义
运行方式：
get_define\handlers.py 的main.py
2.运行测试用例
指定 运行 python -m get_testcases.run_testcase
生成报告 allure generate get_testcases/reports_backend_delete/json -o get_testcases/reports_backend_delete/html -c
web查看报告 allure serve get_testcases/reports_backend_delete/json

方式一 (openai 3.0)
如果是java的springboot开发, 用knif4j的文档生成工具，则用host+分组url生成代码
示例：spec="http://172.16.3.232:31860/v2/api-docs?group=1.0"

方式二 (swager 2.0)
如果是开发将内容写在Yapi中，则用导出的方式









