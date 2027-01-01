# py 나눈 후 import 정리 
import os  # 내부 파일 접근
from datetime import datetime  # 시스템 날짜 확인
from config import BASE_DIR, VILLAGE_DIR,CRIMINAL,SUCCESS_TEXT,FAIL_TEXT,DIARY_PASSWORDS,PHONE_PASSWORDS

# 1. 개별 내부 함수 작성하기
## 최대한 서칭해가며 내 힘으로 작성해보기

# do_pwd : 현재 디렉토리 확인
def do_pwd(current_dir):
    """
    현재 폴더의 위치를 확인하게 해줍니다.

    Args:
        current_dir : str

    Returns:
        현재 폴더 위치 출력
        /Users/..까지 다 출력하면 깔끔하지 않음
        BASE_DIR에서의 앞부분은 잘라주기
    """
    path = os.path.relpath(current_dir,BASE_DIR) 
    print(path)


# do_date : 현재 컴퓨터 시스템 날짜 확인
def do_date():
    """
    현재 시스템의 날짜를 확인하게 해줍니다.

    Args;
        없음

    Returns:
        현재 시스템 날짜를 사용자가 눈으로 확인할 수 있도록 도와줌 %Y-%m-%d %H:%M 형식으로 바꾸기

    """

    current_time= datetime.now().strftime('%Y-%m-%d %H:%M')
    print(current_time)

# do_ls : 현재 폴더의 내부 폴더/파일을 확인하는 함수 작성
def do_ls(current_dir,show_hidden= False):
    """
    현재 폴더의 내부 폴더/ 파일을 확인해줍니다.

    Args:
        current_dir : str
        show_hidden : boolean

    Returns:
        파일 목록들을 또 그안에서 폴더끼리, 파일끼리 묶어서 출력해줍니다.

    <조건>
    *ls일때 : . 파일을 보여주지 않음 
    
    *ls -a일때 : . 파일까지 보여줌
    
    
    *또한, 사용자가 pwd랑 cd, cat 사용을 헷갈리지 않도록 파일과 폴더 정리 필요
    """

    file_list = os.listdir(current_dir)

    if not show_hidden:  # ls 일때
        file_list = [name for name in file_list if not name.startswith(".")] # .으로 시작하는 문서까지 공유

    # 폴더이면 cd, 파일이면 cat을 하기 위해서 폴더랑 파일 구분
    another_folder_list = [fold for fold in file_list if os.path.isdir(os.path.join(current_dir, fold))]
    also_file_list = [file for file in file_list if not os.path.isdir(os.path.join(current_dir, file))]

    # 폴더가 있을 때만 출력함
    if another_folder_list:
        print("[폴더] cd로 들어갈 수 있어요.")
        print(*another_folder_list, sep=", ") # 리스트 요소 꺼내서 sep과 구분 

    # 파일이 있을 때만 출력함
    if also_file_list:
        print("[파일] cat이나 grep으로 읽을 수 있어요.")
        print(*also_file_list, sep=", ")


# do_cd : 현재 폴더에서 다른 폴더로 이동하는 도구
def do_cd(current_dir, target_dir):
    """
    현재 폴더에서 다른 폴더로 이동하는 도구

    Args:
        current_dir : str
        target_dir : str

    Returns:
        새 위치를 반환
        
    <경우>
    1. cd 에밀리네집/책상 처럼 여러번 이동하려할때 :: /가 있을 때 current_dir 반환
    2. cd 루카스네집에서 바로 cd 에밀리네집으로 가려고 했을때 :: abspath로 했을때 존재하지 
    3. 마을 밖으로 나가서 main.py를 보려고 했을때 :: 경로가 마을 경로로 시작하지 않을때 current_dir 반환
    4. cd 는 폴더로만 이동이 가능한데 파일로 이동하려고 할떄 :: 파일이면 current_dir 반환
    """
    if "/" in target_dir:
        print("한 번에 한 곳만 이동할 수 있어요. 하나씩 나눠서 이동해 보세요.")
        print("cd 에밀리네집/책상 (X) / cd 에밀리네집 -> cd 책상 (O)")
        return current_dir 

    new_path = os.path.abspath(os.path.join(current_dir, target_dir))
    
    if not os.path.exists(new_path):
        print("지금 있는 곳 안에 그런 폴더는 없어요.")
        print("혹시 다른집으로 갈 의도였다면 cd ..로 집 밖으로 나간뒤 이동하는건 어때요?")
        return current_dir

    if not new_path.startswith(VILLAGE_DIR): # VILLAGE_DIR 만큼 비교
        print("마을 밖으로 이동하려고 하지 말아요. 위험해요.")
        return current_dir
    
    if os.path.isfile(new_path):
            print("폴더만 cd를 쓸 수 있어요. 파일을 읽고 싶으면 cat이나 grep을 써보는건 어때요?")
            return current_dir

    return new_path


# do_cat : 파일의 내용을 읽을 수 있도록 해줌
def do_cat(current_dir, filename):
    """
    파일의 내용을 읽을 수 있도록 도와줍니다.

    Args:
        current_dir: str
        filename : str

    Returns:
        파일 내역을 읽어서 출력
        
    <조건>
    1. 있긴 하지만 폴더인 경우 :: None 리턴 > 재시도
    2. 파일도 폴더도 아닌 경로인 경우 :: 앞에서 blocking
    3. 폴더인 경우 :: 파일이 아니면 None 리턴 > 재시도
    3. 잠금이 안풀린 곳에서 열려는 경우 :: 다시 잠금을 풀고 새로운 명령어 실행하도록 안내 
    >> 위 경우를 모두 진행 
    """
    # filename이 단일 파일명이 아니라 에밀리네집/일기장.txt처럼 /가 들어가 있는 예외 경우 검토 
    if "/" in filename:
        print("지금 있는 곳의 파일만 읽을 수 있어요. cd로 먼저 이동해주세요.")
        return

    full_path = os.path.join(current_dir, filename)

    # 파일도 폴더도 없는 이름인 경우
    if not os.path.exists(full_path):
        print("그런 이름의 파일이 없네요. ls로 다시 확인해보세요.")
        print("혹시 다른집으로 가서 파일을 읽고 싶었다면 cd ..로 집 밖으로 나간뒤 cat을 해보는건 어때요?")
        return

    # 있긴 하지만 파일이 아닌 경우
    if not os.path.isfile(full_path):
        print("폴더는 cat으로 읽을 수 없어요. cd로 들어가서 ls로 파일을 확인해보세요.")
        return

    # 잠긴 파일인데 비밀번호를 못 푼 경우
    if not check_lock(current_dir, filename):
        print("아직 잠금이 풀리지 않았네요. 비밀번호를 알아낸 뒤 다시 입력해보세요.")
        return

    with open(full_path, "r", encoding="utf-8") as f:
        result = f.read()

    print(result)


# do_grep : 찾는 글자만 골라주는 역할 (선택적 -> 유저가 발견하고 쓸지는 모르곘음)
def do_grep(current_dir, search_word, filename):
    """
    파일에서 찾는 글자를 찾아줍니다.

    Args:
        current_dir : str
        search_word : str
        filename : str


    Returns:
        파일에서 찾은 줄만 출력해줌
    
    *do_cat의 코드와 별차이 없음
    """

    # filename이 단일 파일명이 아니라 에밀리네집/일기장.txt처럼 /가 들어가 있는 예외 경우 검토 
    if "/" in filename:
        print("지금 있는 곳의 파일만 읽을 수 있어요. cd로 먼저 이동해주세요.")
        return

    full_path = os.path.join(current_dir, filename)

    # 파일도 폴더도 없는 이름인 경우
    if not os.path.exists(full_path):
        print("그런 이름의 파일이 없네요. ls로 다시 확인해보세요.")
        print("혹시 다른집으로 가서 파일을 읽고 싶었다면 cd ..로 집 밖으로 나간뒤 grep을 해보는건 어때요?")
        return

    # 있긴 하지만 파일이 아닌 경우
    if not os.path.isfile(full_path):
        print("폴더에는 grep을 쓸 수 없어요. cd로 들어가서 ls로 파일을 확인해보세요.")
        return

    # 잠긴 파일인데 비밀번호를 못 푼 경우
    if not check_lock(current_dir, filename):
        print("아직 잠금이 풀리지 않았네요. 비밀번호를 알아낸 뒤 다시 입력해보세요.")
        return

    found = False

    with open(full_path, "r", encoding="utf-8") as f:
        for line in f:
            if search_word in line:
                print(line.strip())
                found = True
    if not found :
        print("찾는 내용이 보이지 않네요. 다른 글자로 찾아보는 건 어때요?")


# do_echo : 실제 범인의 이름을 맞추고 파싱하는 역할
def do_echo(suspect_name):

    """
    실제 범인의 이름을 맞추고 뽑아줍니다.

    Args:
        suspect_name: str -> CRIMINAL과 비교 

    Returns:
        게임이 끝났는지 확인 True 혹은 False

    *기회가 1번밖에 없기 때문에 정말 지목할건지 한번 더 물어보는 구조
    """

    if input(">> 정말 지목할까요? (y/n): ").lower().strip() == "y":

        if suspect_name == CRIMINAL:
            print(SUCCESS_TEXT)
            return True
        else:
            print(FAIL_TEXT)
            print("더 자세히 들여다 보아요.. 다시 도전해보세요.")
            return False

    else:
        print("흠.. 그러면 더 고민을 해보죠.")
        return False



# check_lock : 일기장, 휴대폰 (전화기록, 문자기록)의 잠금을 푸는 역할
def check_lock(current_dir, filename):
    """
    일기장.txt, 휴대폰의 전화기록.txt, 문자기록.txt의 잠금을 풀어줍니다.

    Args:
        current_dir : str
        filename : str

    Returns:
        True : 열어도 됨 / False : 비밀번호가 틀려서 못 엶
    *do_cat에서 바로 current_dir이름을 받음 
    """
    # 2가지 경우 마다 input 메시지가 다르기 때문에 따로 입력 
    # 일기장인 경우
    if filename == "일기장.txt":
        answer = DIARY_PASSWORDS
        typed = input(">> 🔒 일기장이 잠겨있어요. 오늘 날짜 4자리 입력 (예: 1월 5일 -> 0105 / 모르면 엔터 후 date): ").strip()
        
        if typed == answer:
            return True
        else:
            return False
    # 휴대폰 안에 문자.txt, 통화기록.txt인 경우 
    elif filename in ["문자.txt", "통화기록.txt"]:
        for house, password in PHONE_PASSWORDS.items():
            if house in current_dir:
                answer = password

        typed = input(">> 🔒 휴대폰이 잠겨있어요. 비밀번호 4자리 입력 (모르면 엔터 후 주변 파일에서 힌트 찾기): ").strip()
        if typed == answer:
            return True
        else:
            return False

    else:
        return True
