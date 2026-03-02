"use client";

import { useState } from "react";
import { ArrowRight, Instagram, Loader2 } from "lucide-react";
import { motion, AnimatePresence } from "framer-motion";
import DownloadCard from "../components/DownloadCard";
import { getVideoInfo, downloadMedia } from "../lib/api";

export default function Home() {
    const [url, setUrl] = useState("");
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState<string | null>(null);
    const [info, setInfo] = useState<any>(null);
    const [downloading, setDownloading] = useState(false);

    const handleSubmit = async (e: React.FormEvent) => {
        e.preventDefault();
        if (!url) return;

        setLoading(true);
        setError(null);
        setInfo(null);

        try {
            const data = await getVideoInfo(url);
            setInfo(data);
        } catch (err: any) {
            setError(err.message || "Videoya ulaşılamadı. Linki kontrol ediniz.");
        } finally {
            setLoading(false);
        }
    };

    const handleDownload = async (type: 'mp4' | 'mp3') => {
        setDownloading(true);
        try {
            await downloadMedia(url, type);
        } catch (err) {
            setError("İndirme sırasında bir hata oluştu.");
        } finally {
            setDownloading(false);
        }
    };

    return (
        <main className="flex min-h-screen flex-col items-center justify-center p-4 md:p-24 bg-background selection:bg-primary/20">
            <div className="w-full max-w-2xl text-center space-y-8">

                {/* Header */}
                <motion.div
                    initial={{ opacity: 0, y: -20 }}
                    animate={{ opacity: 1, y: 0 }}
                    className="space-y-4"
                >
                    <div className="inline-flex items-center justify-center p-3 bg-gradient-to-br from-pink-500 via-purple-500 to-indigo-500 rounded-2xl shadow-lg mb-4">
                        <Instagram className="w-8 h-8 text-white" />
                    </div>
                    <h1 className="text-4xl md:text-6xl font-bold tracking-tight bg-clip-text text-transparent bg-gradient-to-r from-pink-500 via-purple-500 to-indigo-500">
                        RealReelSave
                    </h1>
                    <p className="text-muted-foreground text-lg md:text-xl">
                        Instagram Reels ve Müziklerini saniyeler içinde indirin!
                    </p>
                </motion.div>

                {/* Search Input */}
                <motion.form
                    initial={{ opacity: 0 }}
                    animate={{ opacity: 1 }}
                    transition={{ delay: 0.2 }}
                    onSubmit={handleSubmit}
                    className="relative w-full max-w-lg mx-auto"
                >
                    <div className="relative group">
                        <div className="absolute -inset-0.5 bg-gradient-to-r from-pink-500 via-purple-500 to-indigo-500 rounded-xl blur opacity-25 group-hover:opacity-50 transition duration-200"></div>
                        <div className="relative flex items-center bg-card rounded-xl shadow-xl overflow-hidden border border-border/50">
                            <input
                                type="text"
                                placeholder="Instagram Linki Yapıştırın..."
                                value={url}
                                onChange={(e) => setUrl(e.target.value)}
                                className="w-full px-6 py-4 bg-transparent outline-none text-foreground placeholder-muted-foreground"
                            />
                            <button
                                type="submit"
                                disabled={loading || !url}
                                className="px-6 py-4 bg-transparent text-primary hover:text-primary/80 transition-colors disabled:opacity-50 disabled:cursor-not-allowed"
                            >
                                {loading ? <Loader2 className="animate-spin" /> : <ArrowRight />}
                            </button>
                        </div>
                    </div>
                </motion.form>

                {/* Error Message */}
                <AnimatePresence>
                    {error && (
                        <motion.div
                            initial={{ opacity: 0, height: 0 }}
                            animate={{ opacity: 1, height: 'auto' }}
                            exit={{ opacity: 0, height: 0 }}
                            className="text-destructive font-medium bg-destructive/10 px-4 py-2 rounded-lg inline-block"
                        >
                            {error}
                        </motion.div>
                    )}
                </AnimatePresence>

                {/* Result Card */}
                <div className="flex justify-center w-full">
                    <AnimatePresence>
                        {info && (
                            <DownloadCard
                                info={info}
                                onDownload={handleDownload}
                                downloading={downloading}
                            />
                        )}
                    </AnimatePresence>
                </div>

            </div>
        </main>
    );
}
