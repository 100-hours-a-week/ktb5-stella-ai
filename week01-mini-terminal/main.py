import os  # 내부 파일 접근
from datetime import datetime  # 시스템 날짜 확인
from config import (BASE_DIR, VILLAGE_DIR,START_DIR, 
                    CRIMINAL,SUSPECTS,
                    SUCCESS_TEXT,INFO_TEXT,FAIL_TEXT,HELP_TEXT,
                    DIARY_PASSWORDS,PHONE_PASSWORDS)

from commands import (do_pwd, do_date, do_ls, do_cd, do_cat,do_grep, do_echo, check_lock)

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
