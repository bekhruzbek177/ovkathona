from modeltranslation.translator import translator, TranslationOptions,register
from .models import *



@register(Picture)
class PictureTranslationOptions(TranslationOptions):
    fields = ('title','author')


@register(filial)
class filialTranslationOptions(TranslationOptions):
    fields = ('country',)

@register(About)
class AboutTranslationOptions(TranslationOptions):
    fields = ('title','description') 
