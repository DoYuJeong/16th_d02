from django.db import models

# Create your models here.
# App에서 사용 할 모델(데이터) 정의
# 예) 학생 여러 명 관리하는 프로그램을 작성
# 학생 1명당
# Student
# name, age, gender, birthday 객체 1개씩
# 게시판 >> 게시글이 여러개 있는 것
# 게시글 하나를 저장할 모델을 생성
# 모델은 단순 데이터 덩어리가 아니라 ORM 기능도 포함

class Article(models.Model):
    # 사용할 데이터의 이름과 형식 지정
    # title - 글자(짧은 글자)
    # 내용 - 글자(긴 글자)
    # 나이 - 숫자
    # 작성일 - 날짜

    title = models.CharField(max_length=20)
    content = models.TextField()
    # 작성일 - 일자 + 작성시간(처음 데이터가 추가(add)될 때 작성)
    created_at = models.DateTimeField(auto_now_add=True)
    # 수정일(수정할 때마다 현재 시간 변경)
    updated_at = models.DateTimeField(auto_now=True)

