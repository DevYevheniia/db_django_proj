from django.db import models
from  django.contrib.auth import get_user_model

# Завжди додавай __str__ якщо модель має:
# - поле name, title, username, email
# — тобто будь-яке поле яке ідентифікує об'єкт для людини

User = get_user_model()
        # Тепер User — це динамічне посилання.

class Book(models.Model):
    # Це означає:
    # створюється таблиця в БД
    # Django ORM генерує SQL
    # з’являється Manager objects
    # можна робити .filter(), .create(), .get()
    name = models.CharField(max_length=100, verbose_name='Назва книги')
            # У БД буде varchar(100).
    published_at = models.DateField(verbose_name='Дата випуску')
    author = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    is_available = models.BooleanField(default=True)

            # ForeignKey Це:
            # колонка author_id
            # яка зберігає ID користувача
            # зовнішній ключ у БД
            # У пам’яті Django робить JOIN автоматично.

            # on_delete=models.DO_NOTHING
            # Що станеться якщо видалити автора?
            # DO_NOTHING означає:
            # БД не буде автоматично нічого робити.
            # Але якщо в БД стоїть реальний foreign key constraint — отримаєш помилку.
            # далі вчитель це виправляє на:
            # author = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    # Виправлення вчителя:
    # DO_NOTHING — якщо видалити автора, книга залишається з author_id який вказує на неіснуючий запис. БД кине помилку при спробі зробити JOIN.
    # SET_NULL — якщо видалити автора, Django автоматично ставить author_id = NULL. Книга існує, просто без автора.
    # Якщо подумати, то книга може існувати без автора — наприклад анонімні твори, або автор видалений з системи. Дані не втрачаються.
    # null=True обов'язковий — без нього SET_NULL неможливий. БД має дозволяти порожнє значення в колонці.

    def __str__(self):
        return f'{self.name} ({self.published_at}) - {self.author}'
            # варіанти з видаленням author = models.ForeignKey(User, on_delete=models.DO_NOTHING):
            # Заборонити видалення (PROTECT)
            # Видалити книги разом з автором (CASCADE)
            # Залишити книгу без автора (SET_NULL)
            # Нічого не робити (DO_NOTHING)

        # Завжди актуально — бо обчислюється в момент звернення. Не може розсинхронізуватись.
    @property   # @property: декоратор який дозволяє викликати метод як атрибут — без дужок
    def is_on_market(self):  # ← бізнес-правило "що значить доступна"
                    # is_on_market тут як обчислюване поле. Воно не зберігається в БД, а обчислюється динамічно з існуючих полів. "Книга доступна на ринку якщо вона є в наявності І має автора."
        return all([
        self.is_available,
        self.author is not None,
    ])
# Цей спосіб постійного звернення до бд має підстави: якщо б ми створили поле is_on_market в бд, то отримали б проблему: два поля які залежать одне від одного — це дублювання даних. В БД є навіть принцип — нормалізація — дані які можна обчислити не зберігають окремо.
                    # Була помилка на уроці :
                    # all(self.is_available and self.author)
                    # all() в Python приймає ітерабельний об'єкт — список, кортеж. А тут передається результат and — просто одне значення.
                    # тому я зміню те що використав вчитель:
                    # @property
                    # def is_on_market(self):
                    #     return self.is_available and bool(self.author)
                    # Або якщо умов більше:
                    # python@property
                    # def is_on_market(self):
                    #     return all([
                    #         self.is_available,
                    #         self.author is not None,
                    #     ])

    def clean(self) -> None:
        return super().clean()

    class Meeting(models.Model):
        title = models.CharField(max_length=150)
        shedule = models.BooleanField(default=False)


    # покращення в архитектурі:
    # у моделі — стан (is_visible)
    # у менеджері — фільтрація (visible())
    # у view — тільки використання
    # View не повинна вирішувати, що таке “видимий”.
    # View — це диспетчер.
