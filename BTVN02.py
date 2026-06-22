from abc import ABC, abstractmethod


# ==================================
# ABSTRACT CLASS
# ==================================

class BaseLesson(ABC):

    platform_name = "Rikkei Academy LMS"
    base_completion_points = 10

    def __init__(self, lesson_code, lesson_title):
        self.lesson_code = lesson_code
        self.lesson_title = lesson_title
        self.__duration_minutes = 0

    # Property chỉ đọc
    @property
    def duration_minutes(self):
        return self.__duration_minutes

    def add_duration(self, minutes):
        if minutes <= 0:
            raise ValueError(
                "Thời lượng bài học và thông số kiểm thử không được nhỏ hơn hoặc bằng 0"
            )
        self.__duration_minutes += minutes

    @property
    def lesson_title(self):
        return self.__lesson_title

    @lesson_title.setter
    def lesson_title(self, title):
        self.__lesson_title = " ".join(title.strip().upper().split())

    @staticmethod
    def validate_lesson_code(lesson_code):
        return lesson_code.startswith("LMS") and len(lesson_code) == 10

    @classmethod
    def update_base_points(cls, new_points):
        cls.base_completion_points = new_points

    @abstractmethod
    def calculate_completion_score(self):
        pass

    @abstractmethod
    def update_content(self, new_data):
        pass

    def __add__(self, other):
        if not isinstance(other, BaseLesson):
            return NotImplemented
        return self.duration_minutes + other.duration_minutes

    def __lt__(self, other):
        if not isinstance(other, BaseLesson):
            return NotImplemented
        return self.duration_minutes < other.duration_minutes


# ==================================
# VIDEO LESSON
# ==================================

class VideoLesson(BaseLesson):

    def __init__(self, lesson_code, lesson_title):
        super().__init__(lesson_code, lesson_title)
        self.video_quality = "1080p"
        self.view_count = 0

    def play_video(self):
        self.view_count += 1

    def update_content(self, new_data):
        self.video_quality = new_data

    def calculate_completion_score(self):
        return (
            self.base_completion_points
            + self.duration_minutes * 0.5
        )


# ==================================
# CODING CHALLENGE
# ==================================

class CodingChallenge(BaseLesson):

    def __init__(self, lesson_code, lesson_title):
        super().__init__(lesson_code, lesson_title)
        self.number_of_testcases = 5
        self.difficulty_multiplier = 1.5

    def update_content(self, new_data):

        if new_data <= 0:
            raise ValueError(
                "Thời lượng bài học và thông số kiểm thử không được nhỏ hơn hoặc bằng 0"
            )

        self.number_of_testcases = new_data

    def calculate_completion_score(self):
        return (
            self.base_completion_points
            * self.number_of_testcases
            * self.difficulty_multiplier
        )


# ==================================
# HYBRID ASSESSMENT
# ==================================

class HybridAssessment(VideoLesson, CodingChallenge):

    def __init__(self, lesson_code, lesson_title):
        super().__init__(lesson_code, lesson_title)

        self.number_of_testcases = 5
        self.difficulty_multiplier = 1.5

    def update_content(self, new_data):

        if new_data <= 0:
            raise ValueError(
                "Thời lượng bài học và thông số kiểm thử không được nhỏ hơn hoặc bằng 0"
            )

        self.number_of_testcases = new_data

    def calculate_completion_score(self):

        video_score = (
            self.base_completion_points
            + self.duration_minutes * 0.5
        )

        coding_score = (
            self.number_of_testcases
            * self.difficulty_multiplier * 10
        )

        return video_score + coding_score


# ==================================
# DUCK TYPING
# ==================================

class AWSS3StorageService:

    def upload_lesson(self, lesson):
        print("[AWS S3]")
        print(
            f"Upload thành công bài học "
            f"{lesson.lesson_code}"
        )


class GoogleCloudStorageService:

    def upload_lesson(self, lesson):
        print("[Google Cloud]")
        print(
            f"Upload thành công bài học "
            f"{lesson.lesson_code}"
        )


def sync_to_cloud(cloud_service, lesson):

    try:
        cloud_service.upload_lesson(lesson)

    except AttributeError:
        print(
            "Dịch vụ lưu trữ đám mây không hợp lệ hoặc chưa ký kết chứng chỉ API liên thông"
        )


# ==================================
# MENU
# ==================================

lessons = []
current_lesson = None

while True:

    print("\n===== RIKKEI ACADEMY LMS SIMULATOR PRO =====")
    print("1. Khởi tạo bài học")
    print("2. Xem thông tin & MRO")
    print("3. Cập nhật nội dung")
    print("4. Tính điểm hoàn thành")
    print("5. Overloading")
    print("6. Đồng bộ Cloud")
    print("7. Thoát")

    choice = input("Chọn chức năng: ")

    # ==========================
    # CHỨC NĂNG 1
    # ==========================

    if choice == "1":

        print("\n1. Video Lesson")
        print("2. Coding Challenge")
        print("3. Hybrid Assessment")

        lesson_type = input("Chọn loại: ")

        lesson_code = input(
            "Nhập mã bài học: "
        )

        if not BaseLesson.validate_lesson_code(
                lesson_code):
            print(
                "Mã bài học không hợp lệ!"
            )
            continue

        lesson_title = input(
            "Nhập tiêu đề: "
        )

        if lesson_type == "1":
            current_lesson = VideoLesson(
                lesson_code,
                lesson_title
            )

        elif lesson_type == "2":
            current_lesson = CodingChallenge(
                lesson_code,
                lesson_title
            )

        elif lesson_type == "3":
            current_lesson = HybridAssessment(
                lesson_code,
                lesson_title
            )

        else:
            print("Lựa chọn không hợp lệ")
            continue

        lessons.append(current_lesson)

        print("Khởi tạo thành công!")
        print(
            "Tiêu đề:",
            current_lesson.lesson_title
        )

    # ==========================
    # CHỨC NĂNG 2
    # ==========================

    elif choice == "2":

        if current_lesson is None:
            print("Chưa có bài học")
            continue

        print("\n--- THÔNG TIN ---")
        print(
            "Loại:",
            type(current_lesson).__name__
        )
        print(
            "Mã:",
            current_lesson.lesson_code
        )
        print(
            "Tiêu đề:",
            current_lesson.lesson_title
        )
        print(
            "Thời lượng:",
            current_lesson.duration_minutes
        )

        print("\nMRO:")

        for cls in type(
                current_lesson).mro():
            print(cls.__name__)

    # ==========================
    # CHỨC NĂNG 3
    # ==========================

    elif choice == "3":

        if current_lesson is None:
            print("Chưa có bài học")
            continue

        print("1. Tăng lượt xem")
        print("2. Cập nhật thông số")

        sub_choice = input("Chọn: ")

        try:

            if sub_choice == "1":

                if isinstance(
                        current_lesson,
                        (VideoLesson,
                         HybridAssessment)
                ):

                    current_lesson.play_video()

                    print(
                        "Lượt xem:",
                        current_lesson.view_count
                    )

                else:
                    print(
                        "Chỉ dành cho Video hoặc Hybrid"
                    )

            elif sub_choice == "2":

                duration = int(
                    input(
                        "Nhập thời lượng(phút): "
                    )
                )

                current_lesson.add_duration(
                    duration
                )

                if isinstance(
                        current_lesson,
                        (CodingChallenge,
                         HybridAssessment)
                ):

                    testcase = int(
                        input(
                            "Nhập testcase: "
                        )
                    )

                    current_lesson.update_content(
                        testcase
                    )

                else:

                    quality = input(
                        "Nhập chất lượng video: "
                    )

                    current_lesson.update_content(
                        quality
                    )

                print("Cập nhật thành công")

        except ValueError as error:
            print(error)

    # ==========================
    # CHỨC NĂNG 4
    # ==========================

    elif choice == "4":

        if current_lesson is None:
            print("Chưa có bài học")
            continue

        score = (
            current_lesson
            .calculate_completion_score()
        )

        print(
            f"Điểm hoàn thành: {score:.1f} XP"
        )

    # ==========================
    # CHỨC NĂNG 5
    # ==========================

    elif choice == "5":

        if len(lessons) < 2:
            print(
                "Cần ít nhất 2 bài học"
            )
            continue

        other_lesson = lessons[0]

        if other_lesson == current_lesson:
            other_lesson = lessons[1]

        print(
            "So sánh:",
            current_lesson < other_lesson
        )

        print(
            "Tổng thời lượng:",
            current_lesson + other_lesson
        )

    # ==========================
    # CHỨC NĂNG 6
    # ==========================

    elif choice == "6":

        if current_lesson is None:
            print("Chưa có bài học")
            continue

        print("1. AWS")
        print("2. Google Cloud")

        cloud = input("Chọn: ")

        if cloud == "1":
            service = AWSS3StorageService()

        else:
            service = (
                GoogleCloudStorageService()
            )

        sync_to_cloud(
            service,
            current_lesson
        )

    # ==========================
    # CHỨC NĂNG 7
    # ==========================

    elif choice == "7":
        print("Thoát chương trình!")
        break

    else:
        print("Lựa chọn không hợp lệ")