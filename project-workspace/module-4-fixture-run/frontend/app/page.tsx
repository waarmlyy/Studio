export default function Home() {
  return (
    <main className="bg-white text-[16px] text-neutral-900">
      {/* Hero */}
      <section className="py-[60px] md:py-[120px] px-6 md:px-12">
        <p className="text-[16px] font-bold tracking-widest uppercase">Studio</p>
        <p className="text-[16px] text-neutral-600 mt-4">
          Brand identities for small businesses that mean business.
        </p>
      </section>

      {/* Case Study 1 */}
      <section className="py-[60px] md:py-[120px]">
        <div className="w-full h-[480px] bg-neutral-200 rounded-[8px]" />
        <div className="px-6 md:px-12 mt-8">
          <h2 className="text-[48px] font-semibold leading-tight">Harvest Roots</h2>
          <p className="text-[16px] text-neutral-600 mt-4">
            A farm-to-table grocer needed a mark that felt rooted and modern at once.
          </p>
        </div>
      </section>

      {/* Case Study 2 */}
      <section className="py-[60px] md:py-[120px]">
        <div className="w-full h-[480px] bg-neutral-300 rounded-[8px]" />
        <div className="px-6 md:px-12 mt-8">
          <h2 className="text-[48px] font-semibold leading-tight">Solstice Spa</h2>
          <p className="text-[16px] text-neutral-600 mt-4">
            A day spa launching its rebrand wanted warmth without cliche wellness tropes.
          </p>
        </div>
      </section>

      {/* Case Study 3 */}
      <section className="py-[60px] md:py-[120px]">
        <div className="w-full h-[480px] bg-neutral-400 rounded-[8px]" />
        <div className="px-6 md:px-12 mt-8">
          <h2 className="text-[48px] font-semibold leading-tight">Ironvale Coffee</h2>
          <p className="text-[16px] text-neutral-600 mt-4">
            A specialty roaster needed packaging that stood out on a crowded shelf.
          </p>
        </div>
      </section>

      {/* Studio Positioning */}
      <section className="py-[60px] md:py-[120px] px-6 md:px-12">
        <p className="text-[16px] text-neutral-700 max-w-xl">
          We are a three-person studio that builds brand identities with the patience of a craftsperson and the clarity of a strategist.
        </p>
        <p className="text-[16px] text-neutral-700 max-w-xl mt-4">
          Every project is handled start to finish by the same small team — no hand-offs, no junior work.
        </p>
      </section>

      {/* Contact */}
      <section className="py-[60px] md:py-[120px] px-6 md:px-12">
        <form className="max-w-lg flex flex-col gap-6">
          <div className="flex flex-col gap-2">
            <label htmlFor="name" className="text-[16px] text-neutral-700">
              Name
            </label>
            <input
              id="name"
              name="name"
              type="text"
              className="rounded-[8px] border border-neutral-300 px-4 py-3 text-[16px] text-neutral-900 outline-none focus:border-neutral-500"
            />
          </div>

          <div className="flex flex-col gap-2">
            <label htmlFor="email" className="text-[16px] text-neutral-700">
              Email
            </label>
            <input
              id="email"
              name="email"
              type="email"
              className="rounded-[8px] border border-neutral-300 px-4 py-3 text-[16px] text-neutral-900 outline-none focus:border-neutral-500"
            />
          </div>

          <div className="flex flex-col gap-2">
            <label htmlFor="message" className="text-[16px] text-neutral-700">
              Message
            </label>
            <textarea
              id="message"
              name="message"
              rows={5}
              className="rounded-[8px] border border-neutral-300 px-4 py-3 text-[16px] text-neutral-900 outline-none focus:border-neutral-500 resize-none"
            />
          </div>

          <button
            type="submit"
            className="rounded-[8px] bg-[#2B5CE6] px-8 py-3 text-[16px] font-medium text-white self-start"
          >
            Send inquiry
          </button>
        </form>
      </section>
    </main>
  );
}
