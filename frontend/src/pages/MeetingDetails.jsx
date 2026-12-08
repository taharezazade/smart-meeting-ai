import { useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";

import toast from "react-hot-toast";

import { ArrowRight, DocumentText, Music, Clock } from "iconsax-react";

import { meetingApi } from "../services/api";

export default function MeetingDetails() {
  const { meetingId } = useParams();

  const [meeting, setMeeting] = useState(null);

  const [loading, setLoading] = useState(true);

  useEffect(() => {
    async function fetchMeeting() {
      try {
        const response = await meetingApi.getById(meetingId);

        setMeeting(response.data);
      } catch {
        toast.error("اطلاعات جلسه دریافت نشد.");
      } finally {
        setLoading(false);
      }
    }

    fetchMeeting();
  }, [meetingId]);

  if (loading) {
    return (
      <div className="grid min-h-64 place-items-center">
        <span className="loading loading-spinner loading-lg text-primary" />
      </div>
    );
  }

  if (!meeting) {
    return (
      <section className="glass-pannel mx-auto max-w-3xl p-8 text-center">
        <h2 className="text-xl font-bold">جلسه پیدا نشد.</h2>

        <Link to="/history" className="btn btn-primary mt-5">
          مشاهده تاریخچه
        </Link>
      </section>
    );
  }

  return (
    <section className="mx-auto max-w-5xl space-y-6">
      <Link to="/history" className="btn btn-accent rounded-lg btn-sm">
        <ArrowRight size={18} />
        بازگشت به تاریخچه
      </Link>

      <div className="glass-panel space-y-6 p-8">
        <div>
          <p className="mb-2 text-sm font-semibold text-primary">جزئیات جلسه</p>

          <h1 className="text-2xl font-black">{meeting.title}</h1>
        </div>

        <div className="grid gap-4 md:grid-cols-3">
          <div className="glass-chip flex items-center gap-3 p-4">
            <Music className="text-primary" size={24} />

            <div className="min-w-0">
              <p className="text-xs text-base-content/50">نام فایل</p>

              <p className="truncate text-sm font-semibold">
                {meeting.original_filename}
              </p>
            </div>
          </div>

          <div className="glass-chip flex items-center gap-3 p-4">
            <DocumentText className="text-primary" size={24} />

            <div>
              <p className="text-xs text-base-content/50">زبان انتخاب‌شده</p>

              <p className="text-sm font-semibold">{meeting.language}</p>
            </div>
          </div>

          <div className="glass-chip flex items-center gap-3 p-4">
            <Clock className="text-primary" size={24} />

            <div>
              <p className="text-xs text-base-content/50">وضعیت</p>

              <p className="text-sm font-semibold text-success">
                فایل دریافت شده
              </p>
            </div>
          </div>
        </div>

        <div className="alert alert-info">
          فایل با موفقیت روی سرور ذخیره شده است. موتور تبدیل گفتار به متن و
          تحلیل هوشمند هنوز به این مرحله متصل نشده‌اند.
        </div>
      </div>
    </section>
  );
}
