from django.shortcuts import render

# Create your views here.
# 사용자 요청을 처리하는 함수들
# 요청 개수에 맞게 함수 작성
# 메인화면 보여줘
# 추천화면 보여줘
# 베스트셀러화면 보여줘
def index(request):
    return render(request,'libraries/index.html')

def recommend(request):

    books = get_recommend()

    # books = [{"title":"싸피에서살아남기", "author":"김싸피"},
    #          {"title":"싸피에서살아남기2", "author":"김싸피"},
    #          {"title":"싸피에서살아남기3", "author":"이싸피"},
    #          {"title":"싸피에서살아남기4", "author":"박싸피"},
    #          {"title":"싸피에서살아남기5", "author":"도싸피"},]
    context = {
        'book_list': books
    }
    return render(request,'libraries/recommend.html',context)


def best_seller(request):
    return render(request,'libraries/bestseller.html')


####### aladin api 호출 관련 함수 #############
import requests

API_URL = 'http://www.aladin.co.kr/ttb/api/ItemList.aspx'


def get_recommend():
    pass

def get_best_seller():
    pass