# Git & GitHub Workshop
## Your First Contribution 🚀

### هدف تمرین

هدف این تمرین، تجربه عملی کار با Git و GitHub و آشنایی با فرایند مشارکت در یک پروژه مشترک است.

قرار نیست برنامه خاصی پیاده‌سازی کنید! حتی اضافه کردن یک فایل جدید با یک خط کد ساده کافی است.

در پایان تمرین باید بتوانید:

- یک Repository را با `git clone` دریافت کنید.
- یک Branch با نام خودتان بسازید.
- یک تغییر کوچک در پروژه ایجاد کنید.
- تغییرات را Commit و Push کنید.
- یک Pull Request ایجاد کنید.

---

### 1. دریافت دسترسی به Repository

Repository اصلی تمرین:

**https://github.com/ErfanXH/git**

برای انجام تمرین، به دسترسی Write نیاز دارید.

اگر قصد دارید تمرین را انجام دهید، نام کاربری GitHub خود را به مدرس اعلام کنید تا دسترسی لازم برای شما فعال شود.

### 2. دریافت پروژه (Clone)

پس از دریافت دسترسی، ترمینال را باز کنید و دستورهای زیر را اجرا کنید:

```bash
git clone https://github.com/ErfanXH/git.git
cd git
```

### 3. ساخت Branch شخصی

برای خودتان یک Branch با نام کاربری GitHub ایجاد کنید:

```bash
git switch -c YOUR-USERNAME
```

مثلاً:

```bash
git switch -c sara-dev
```

**توجه:** تمام تغییرات باید روی Branch شخصی خودتان انجام شوند، نه روی `main`.

### 4. ایجاد یک تغییر ساده

حالا کافی است یک فایل جدید در پوشه اصلی پروژه ایجاد کنید.

نام فایل را به شکل زیر انتخاب کنید:

`hello_YOUR-USERNAME.py`

برای مثال، داخل فایل `hello_sara-dev.py` فقط این یک خط را بنویسید:

```python
print("Hello from Sara!")
```

همین! تغییر شما آماده است.

البته می‌توانید هر تغییر ساده دیگری نیز ایجاد کنید؛ مهم این است که یک تغییر واقعی در پروژه داشته باشید.

### 5. ثبت تغییرات (Commit)

در ترمینال دستورهای زیر را اجرا کنید:

```bash
git status
git add hello_YOUR-USERNAME.py
git commit -m "Add my first contribution"
```

### 6. ارسال تغییرات به GitHub (Push)

Branch خودتان را به Repository اصلی ارسال کنید:

```bash
git push -u origin YOUR-USERNAME
```

مثلاً:

```bash
git push -u origin sara-dev
```

حالا Branch شما در GitHub قابل مشاهده است.

### 7. ایجاد Pull Request

وارد Repository اصلی در GitHub شوید:

https://github.com/ErfanXH/git

معمولاً GitHub پس از Push کردن Branch، پیشنهاد ایجاد Pull Request را نمایش می‌دهد. روی **Compare & pull request** کلیک کنید.

در غیر این صورت، از بخش **Pull requests** گزینه **New pull request** را انتخاب کنید.

تنظیمات را به شکل زیر قرار دهید:

- **Base repository:** `ErfanXH/git`
- **Base branch:** `main`
- **Head repository:** `ErfanXH/git`
- **Compare branch:** Branch با نام کاربری خودتان

یک عنوان مناسب بنویسید؛ مثلاً:

`Add first contribution - sara-dev`

سپس روی **Create pull request** کلیک کنید.

تبریک! 🎉 شما اولین Pull Request خودتان را ثبت کرده‌اید.

---

### قوانین تمرین

1. هر دانشجو باید با حساب GitHub شخصی خودش مشارکت کند.
2. نام Branch باید شامل نام کاربری GitHub دانشجو باشد.
3. تغییرات باید روی Branch شخصی انجام شوند.
4. مستقیماً روی `main` تغییر ایجاد نکنید.
5. نیازی به تغییر فایل‌های اصلی پروژه یا پیاده‌سازی قابلیت پیچیده نیست.
6. ساده‌ترین تغییر ممکن هم قابل قبول است؛ حتی یک خط `print` در یک فایل جدید!

**مهم‌ترین نکته:** هدف این تمرین نوشتن کد نیست؛ هدف این است که هرکدام از شما حداقل یک بار فرایند واقعی مشارکت در یک پروژه از طریق Git و GitHub را تجربه کنید.
