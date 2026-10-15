from django.shortcuts import render

# Create your views here.
def throw(request):
    # 사용자가 데이터를 입력할 수 있는 화면 응답
    return render(request, 'throw.html')

def catch(request):
    # 사용자가 작성한 데이터를 전달 받아서 결과화면 만들기
    # request: 사용자가 요청한 정보를 포함하는 객체
    #          사용자가 전달한 데이터(요청 파라미터)가 포함됨
    nick_name = request.GET.get('nickname')
    context = {
        'nickname':'홍길동'
    }
    return render(request, 'catch.html', context)

