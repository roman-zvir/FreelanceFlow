"use client";

export function LogoutButton() {
  return (
    <button
      type="button"
      className="text-slate-500 hover:text-white"
      onClick={async () => {
        await fetch("/api/auth/logout", { method: "POST" });
        window.location.href = "/";
      }}
    >
      Вийти
    </button>
  );
}
