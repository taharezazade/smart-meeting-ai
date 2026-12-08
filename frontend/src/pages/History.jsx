import { Clock, SearchNormal1, DocumentText } from "iconsax-react";
import { Link } from "react-router-dom";

export default function History() {
  return (
    <section className="space-y-6">
      <div>
        <h1 className="text-2xl font-black">تاریخچه جلسات</h1>

        <p className="mt-2 text-sm text-base-content/55">
          تمام فایل‌های تحلیل‌شده و نتایج جلسات شما
        </p>
      </div>

      <div className="glass-panel flex flex-col items-center px-6 py-16 text-center">
        <div className="mb-5 grid size-20 place-items-center rounded-3xl bg-primary/10 text-primary">
          <Clock size={38} variant="Bulk" />
        </div>

        <h2 className="text-lg font-bold">هنوز جلسه‌ای ثبت نشده است</h2>

        <p className="mt-3 max-w-md text-sm leading-7 text-base-content/55">
          پس از تحلیل اولین فایل صوتی یا تصویری، اطلاعات جلسه و نتایج پردازش در
          این قسمت نمایش داده می‌شوند.
        </p>

        <Link to="/analyze" className="btn btn-primary mt-7 rounded-xl px-6">
          <DocumentText size={20} />
          تحلیل اولین جلسه
        </Link>
      </div>
    </section>
  );
}
