from flask import Flask, render_template, request
import os
app=Flask(__name__)
app.config["SECRET_KEY"]=os.environ.get("SECRET_KEY","development-only")
WHATSAPP=os.environ.get("WHATSAPP_NUMBER","")
PAGES={
"home":("الرئيسية","مرحباً بكم في سوريا ستور","متجرك لشحن الألعاب والخدمات الرقمية."),
"games":("شحن الألعاب","اختر لعبتك","جواكر، ببجي، فري فاير وغيرها."),
"apps":("شحن التطبيقات","التطبيقات والخدمات الرقمية","تواصل معنا لمعرفة الباقات المتوفرة."),
"payment":("الدفع","الدفع عبر شام كاش","تواصل معنا للحصول على بيانات الدفع الصحيحة قبل التحويل."),
"track":("تتبع الطلب","متابعة طلبك","تواصل مع الدعم وأرسل رقم طلبك."),
"contact":("اتصل بنا","خدمة العملاء","يسعدنا الرد على استفساراتكم."),
"privacy":("الخصوصية والشروط","سياسة الخصوصية","لا ترسل كلمة مرور حسابك. تأكد من بيانات الطلب قبل الدفع. سياسة الاسترجاع وشروط الخدمة تُحدد قبل البيع."),
}
PRODUCTS=[("جواكر","أدخل معرف اللاعب عند التواصل"),("ببجي موبايل","شحن UC"),("فري فاير","شحن الجواهر")]
@app.route("/")
def home(): return render_template("page.html",key="home",pages=PAGES,products=PRODUCTS,whatsapp=WHATSAPP)
@app.route("/<key>")
def page(key):
 if key not in PAGES: return render_template("page.html",key="home",pages=PAGES,products=PRODUCTS,whatsapp=WHATSAPP),404
 return render_template("page.html",key=key,pages=PAGES,products=PRODUCTS,whatsapp=WHATSAPP)
@app.route("/health")
def health(): return "ok"
