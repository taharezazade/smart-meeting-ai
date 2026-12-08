import { Link } from "react-router-dom";

export default function NotFound() {
  return (
    <main className="bg-transparent app-shell grid min-h-screen place-items-center p-8" dir="rtl">
      <div className="glass-panel p-10 text-center">
        <h1 className="text-3xl font-black">صفحه پیدا نشد</h1>
        <Link className="btn btn-primary mt-6" to="/">بازگشت به خانه</Link>
      </div>
    </main>
  );
}
