"use client";

import React, { useState } from 'react';
import { Download, Music, Video, Loader2 } from 'lucide-react';
import { motion } from 'framer-motion';

interface DownloadCardProps {
    info: {
        title: string;
        thumbnail: string;
        uploader?: string;
    };
    onDownload: (type: 'mp4' | 'mp3') => void;
    downloading: boolean;
}

const DownloadCard: React.FC<DownloadCardProps> = ({ info, onDownload, downloading }) => {
    return (
        <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            className="w-full max-w-md bg-card border border-border rounded-xl overflow-hidden shadow-lg mt-8"
        >
            <div className="relative aspect-video w-full bg-black/5">
                <img
                    src={info.thumbnail}
                    alt={info.title}
                    className="w-full h-full object-cover"
                />
            </div>

            <div className="p-6">
                <h3 className="font-semibold text-lg line-clamp-2 mb-1">{info.title}</h3>
                {info.uploader && (
                    <p className="text-sm text-muted-foreground mb-6">@{info.uploader}</p>
                )}

                <div className="grid grid-cols-2 gap-4">
                    <button
                        onClick={() => onDownload('mp4')}
                        disabled={downloading}
                        className="flex items-center justify-center gap-2 bg-primary text-primary-foreground hover:bg-primary/90 h-10 px-4 py-2 rounded-md font-medium transition-colors disabled:opacity-50"
                    >
                        {downloading ? <Loader2 className="w-4 h-4 animate-spin" /> : <Video className="w-4 h-4" />}
                        MP4 İndir
                    </button>

                    <button
                        onClick={() => onDownload('mp3')}
                        disabled={downloading}
                        className="flex items-center justify-center gap-2 bg-secondary text-secondary-foreground hover:bg-secondary/80 h-10 px-4 py-2 rounded-md font-medium transition-colors disabled:opacity-50"
                    >
                        {downloading ? <Loader2 className="w-4 h-4 animate-spin" /> : <Music className="w-4 h-4" />}
                        MP3 İndir
                    </button>
                </div>
            </div>
        </motion.div>
    );
};

export default DownloadCard;
