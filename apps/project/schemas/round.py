from typing import Optional
from ninja import Schema, ModelSchema
from ninja.errors import HttpError
from pydantic import Field, model_validator
from apps.project.models import Round, InfluenceItem

# 输出树状信息的schema
class TreeReturnRound(Schema):
    title: str = Field(..., alias='title')
    key: str = Field(..., alias='key')
    level: str = Field(..., alias='level')

class RoundInfoOutSchema(ModelSchema):
    class Meta:
        model = Round
        exclude = ('remark',)

class EditSchemaIn(Schema):
    beginTime: Optional[str] = None
    best_condition_tem: Optional[str] = None
    best_condition_voltage: Optional[str] = None
    create_datetime: str
    endTime: Optional[str] = None
    grade: str = '3'
    id: int
    ident: str
    key: str
    level: str
    low_condition_tem: Optional[str] = None
    low_condition_voltage: Optional[str] = None
    name: str
    project: int
    title: str
    update_datetime: str
    typical_condition_tem: Optional[str] = None
    typical_condition_voltage: Optional[str] = None
    # 新增
    location: str

class DeleteSchema(Schema):
    title: str
    key: str
    level: str

class CreateRoundOutSchema(ModelSchema):
    class Meta:
        model = Round
        exclude = ['remark']

class CreateRoundInputSchema(ModelSchema):
    class Meta:
        model = Round
        fields = ['beginTime', 'best_condition_tem', 'best_condition_voltage', 'endTime', 'grade', 'ident',
                  'low_condition_tem', 'low_condition_voltage', 'name',
                  'typical_condition_tem', 'typical_condition_voltage', 'key', 'location']
        # 注意：各元素之间必须有逗号，漏写会被 Python 拼成一个不存在的字段名
        fields_optional = ['best_condition_tem', 'best_condition_voltage',
                           'low_condition_tem', 'low_condition_voltage', 'typical_condition_tem',
                           'typical_condition_voltage', 'grade']

    @model_validator(mode='after')
    def check_date_order(self):
        # 7.2 用户差错防御性：轮次起止时间先后由后端独立校验，不依赖前端
        if self.beginTime and self.endTime and self.endTime < self.beginTime:
            raise HttpError(400, message='结束时间不能早于开始时间')
        return self

# influence_item return
class InfluenceItemOutSchema(ModelSchema):
    class Meta:
        model = InfluenceItem
        fields = ['id', 'change_type', 'change_des', 'effect_cases', 'change_influ']

# influence input
class OneItemInputSchema(Schema):
    change_type: str
    change_des: Optional[str] = ""
    effect_cases: Optional[list[str]] = []
    change_influ: Optional[str] = ""

class InfluenceInputSchema(Schema):
    id: int
    round_key: str
    item_list: list[OneItemInputSchema]
