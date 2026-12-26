import AudioUploader from "../components/upload/AudioUploader";

export default function NewAnalysis() {
  return (
    <main className="app-shell min-h-screen px-5 py-10 md:px-10" dir="rtl">
      <section className="mx-auto max-w-4xl">
        <p className="mb-2 text-sm font-bold text-primary">تحلیل جدید</p>
        <h1 className="mb-8 text-3xl font-black">بارگذاری فایل صوتی</h1>
        <AudioUploader />
      </section>
    </main>
  );
}
