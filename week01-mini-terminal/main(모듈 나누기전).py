# 0. 설정
## 필요한 라이브러리 불러오기
import os  # 내부 파일 접근
from datetime import datetime  # 시스템 날짜 확인




## main.py가 있는 폴더를 사용자 위치로 설정
## 마을을 게임 맵의 최상위로 설정 + 초기 게임 위치를 프랭크네집으로 설정
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
VILLAGE_DIR = os.path.join(BASE_DIR, "마을")
START_DIR = os.path.join(VILLAGE_DIR, "프랭크네집")


# 필요한 변수 목록들 정리 : 범인이름 /용의자4명 /일기장비밀번호 /휴대폰비밀번호/ print가 아닌 긴 멘트들 위주
CRIMINAL = "에밀리"
SUSPECTS = ["에밀리", "루카스", "마리아", "제임스"]

## 휴대폰 비밀번호
PHONE_PASSWORDS = { "에밀리네집": "0730", "루카스네집": "3333","마리아네집": "1220","제임스네집": "1987",}

## 일기장 비밀번호 EX) 1219
DIARY_PASSWORDS = datetime.now().strftime("%m%d")

## 게임 시작 화면 문구 정리
INFO_TEXT = """
- 테마: <사라진 블루 다이아몬드💎>
경매 전날 밤, 프랭크 씨의 저택 금고에서
50억짜리 블루 다이아몬드가 사라졌습니다.
금고 안에는 겉보기에 똑같은 가짜 다이아만 남아 있습니다.

🕵️ 용의자는 4명입니다.
- 에밀리 : 프랭크 씨의 보석 감정사
- 루카스 : 프랭크 씨의 조카
- 마리아 : 프랭크 씨의 가정부
- 제임스 : 프랭크 씨의 옆집 이웃 친구

📍 먼저 현재 위치를 확인하고, 사건파일.txt로 사건 기록을 읽어 보세요.
📍 명령어가 어렵다면 help를 입력하세요.
"""

## 명령어 안내 문구 정리
HELP_TEXT = """
- 명령어 안내

[이동하기]
1) pwd: 지금 내가 있는 폴더의 위치 확인
- 사용법: pwd

2) ls: 지금 폴더 안에 있는 폴더/파일 확인
- 사용법: ls

3) cd: 폴더 이동 (한 번에 한 곳만 이동 가능)
- 안으로 들어가기: cd 책상
- 밖으로 나가기: cd ..
- 안되는예: cd 에밀리네집/책상, cd ../에밀리네집

[단서 찾기]
4) cat: 파일 내용 전체 읽기
- 사용법: cat 일기장.txt
- 안되는예: cat 책상/일기장.txt

5) grep: 파일에서 원하는 글자가 든 줄만 골라 읽기
- 사용법: grep 12/19 영수증뭉치.txt

6) date: 오늘 날짜 확인
- 사용법: date

[게임]
7) echo: 범인 지목 (틀려도 계속 조사할 수 있어요)
- 사용법: echo 이름 > 범인.txt

8) help: 명령어 안내 다시 보기
9) exit: 게임 종료

[꼭 알아두기]
- 다른 집에 가려면: cd ..(집 밖으로) -> ls (집 확인) -> cd 집이름
- 다른 폴더의 파일은 cd로 먼저 이동한 뒤 읽을 수 있어요.
- 파일 이름은 ls에 보이는 그대로 입력하세요. (.txt가 보이면 .txt까지)
- 잠긴 파일의 비밀번호는 4자리예요. 틀려도 다시 cat을 입력하면 돼요.

💡 범인은 증거를 쉽게 버리지 않는다..어딘가 숨겨 두었을지도? (리눅스 명령어 중에 숨은 단서를 보는게 있던거 같기도??)
"""

## 성공 및 실패 문구 정리
SUCCESS_TEXT = """
    <사건 해결!!>
    "...어떻게 아셨어요?"
    에밀리의 손에서 감정용 돋보기가 툭 떨어졌습니다.

    축하합니다, 탐정님! 범인을 정확히 지목했습니다.
    블루 다이아몬드는 무사히 프랭크 씨에게 돌아갔습니다.

"""

FAIL_TEXT = """
    <수사 실패..>
    아쉽게도 범인을 잘못 지목했습니다.
    진짜 범인은 아직 마을 어딘가에 숨어 있습니다.
"""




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





# 2. main: 전체 프로세스
def main():
    #2-1 게임 시작 안내 출력
    print("블루 다이아몬드 사건 수사 게임에 오신 것을 환영합니다!")

    # 2-2 게임 시작 여부 확인 > while True마다 step의 단계를 마무리 할 수 있도록 제어 
    ## notion에 적어둔 게임 시작 안내 출력 부분 
    while True:
        answer = input(">> 게임을 시작하시겠습니까? (y/n): ").strip().lower()

        # 게임 시작 == y
        if answer == "y":
            print(INFO_TEXT) ; break

        # 게임 종료 == n -> 바로 main() 종료
        elif answer == "n":
            print("게임을 종료합니다") ; return

        # 재시도 == 잘못된 입력
        else:
            print("잘못된 입력입니다. y 또는 n을 입력해주세요.") ; continue # 계속 무한 루프 


    # 2-3 상태 관리 >> cd로 폴더 위치가 변경됨
    ## 사용자의 현재 위치를 알고 진행하도록 하기
    current_dir = START_DIR # 프랭크네집에서 초기 시작 

    # 2-4 환경 안내 (pwd -> ls -> cat 사건파일.txt 읽어보도록 유도)
    ## 2-4-1 현재 위치 확인 >> 사용자를 프랭크씨네집에 있음을 안내
    print("먼저 pwd로 현재 위치를 확인해보세요.")
    while True:
        parts = input(">> ").split()
        if not parts:
            continue

        elif parts[0] == "help" and len(parts) == 1:
            print(HELP_TEXT) ; continue

        elif parts[0] == "pwd" and len(parts) == 1:
            print(f'현재 위치는 {os.path.basename(current_dir)}입니다.') ; break

        else:
            print("먼저 pwd로 현재 위치를 확인해보세요.") ; continue

    ## 2-4-2 현재 위치의 목록 확인
    print("ls를 찍어서 현재 위치의 목록을 확인해보세요.")
    while True:
        parts = input(">> ").split()
        if not parts: continue

        elif parts[0] == "help" and len(parts) == 1:
            print(HELP_TEXT) ; continue

        elif parts[0] == "ls" and len(parts) == 1:
            print("현재 위치의 목록은 다음과 같습니다.")

            # 목록을 한 줄에 하나씩 출력함
            for name in os.listdir(current_dir):
                print(name)
            break

        else:
            print("먼저 ls로 현재 위치 목록을 확인해보세요.") ; continue

    ## 2-4-3 사건파일 읽기
    print("이제 사건파일.txt를 한번 읽어볼까요? 정확한 띄어쓰기로 입력해주세요.")
    while True:
        parts = input(">> ").split()
        if not parts:
            continue

        elif parts[0] == "help" and len(parts) == 1:
            print(HELP_TEXT) ; continue

        elif parts[0] == "cat" and len(parts) == 2 and parts[1] == "사건파일.txt":
            print("사건파일.txt의 내용은 다음과 같습니다.")
            
            
            with open(os.path.join(current_dir, "사건파일.txt"), "r", encoding="utf-8") as f:
                print(f.read()) ; break
        else:
            print("먼저 cat 사건파일.txt를 입력해 사건파일을 확인해보세요.") ; continue





    # 2-5 자유 조사 -> 범인 지목 전까지 자유롭게 명령어로 입력 가능
    ## 폴더 관련 명령어 pwd, cd / 목록 보려면 ls / 실제 내용 보려면 cat, grep 로 적용
    print("이제 본격적으로 수사를 시작해보세요. (명령어가 어렵다면 help를 입력하세요.)")
    print(" 다른 집에 가려면: cd .. (마을로 나가기) -> ls (집 확인하기) -> cd 집이름 (들어가기)")
    while True:
        # 사용자에게 명령어를 입력받고 띄어쓰기 기준으로 나눔
        parts = input(f"{os.path.relpath(current_dir, BASE_DIR)} >> ").split()

        # 0) 빈 입력이면 다시 입력받음
        if not parts:
            continue

        # 명령어 이름만 꺼냄
        command = parts[0]

        # help: 사용 가능한 명령어 안내함 >> HELP_TEXT 출력
        if command == "help":
            if len(parts) != 1:
                print("사용법: help")
            else:
                print(HELP_TEXT)

        # pwd: 현재 위치 출력함 >> pwd
        elif command == "pwd":
            if len(parts) != 1:
                print("사용법: pwd")
            else:
                do_pwd(current_dir)

        # ls: 현재 위치의 목록 출력함 (-a가 붙으면 숨김 파일까지 >> 과연 사용자는 의도를 찾아낼 수 있는가?)
        elif command == "ls":
            if len(parts) == 1:
                # ls: 숨김 파일 제외 출력함
                do_ls(current_dir, show_hidden=False)
            elif len(parts) == 2 and parts[1] == "-a":
                # ls -a: 숨김 파일 포함 출력함
                do_ls(current_dir, show_hidden=True)
            else:
                print("사용법: ls 또 뭐가 있던거 같긴 하다만? 다시 도전해보세요.")

        # cd: 다른 장소로 이동함
        elif command == "cd":
            if len(parts) != 2:
                print("사용법: cd 장소이름  (예: cd 에밀리네집 / 밖으로 나가기: cd ..)")
            else:
                # 이동한 위치를 current_dir에 다시 담음
                current_dir = do_cd(current_dir, parts[1]) # 위에서 어느 경우더라도 current_dir로 제한

        # cat: 파일 내용 출력함 (잠긴 파일이면 비밀번호 입력 요구함)
        elif command == "cat":
            if len(parts) != 2:
                print("사용법: cat 파일이름  (예: cat 일기장.txt)")
            else:
                do_cat(current_dir, parts[1])

        # grep: 파일에서 특정 글자가 든 줄만 출력함
        elif command == "grep":
            if len(parts) != 3:
                print("사용법: grep 찾을글자 파일이름  (예: grep 12/19 영수증뭉치.txt)")
                print("찾을글자는 띄어쓰기 없이 입력하세요. (가능: 12/19, 불가: 12 / 19)")
            else:
                do_grep(current_dir, parts[1], parts[2])

        # date: 오늘 날짜 출력함
        elif command == "date":
            if len(parts) != 1:
                print("사용법: date")
            else:
                do_date()

        # echo: 범인 지목함 (echo 이름 > 범인.txt)
        elif command == "echo":
            # 형식 확인: ["echo", 이름, ">", "범인.txt"] 4칸이어야 함
            if len(parts) != 4 or parts[2] != ">" or parts[3] != "범인.txt":
                print("범인 지목은 'echo 이름 > 범인.txt' 형식으로 입력하세요. 띄어쓰기에 주의하세요. (예: echo 범인명 > 범인.txt)")
            # 용의자 이름인지 확인
            elif parts[1] not in SUSPECTS:
                print(f"{parts[1]}은(는) 용의자가 아니에요. 오타가 있진 않나요? 용의자: {', '.join(SUSPECTS)}")
            else:
                # 지목이 끝나면 게임 종료함
                if do_echo(parts[1]):
                    print("게임을 종료합니다.")
                    break

        # exit: 게임 종료함
        elif command == "exit":
            print("게임을 중단합니다.")
            break

        # 그 외: 모르는 명령어 안내함
        else:
            print("모르는 명령어예요. help를 입력해 보세요.")


# 3. 실행
if __name__ == "__main__": # 모듈 파일이름이 __main__일때 실행 
    main()
