import {Config} from '@remotion/cli/config';

Config.setVideoImageFormat('jpeg');
Config.setJpegQuality(95);
Config.setCodec('h264');
Config.setPixelFormat('yuv420p');
// Near-lossless intermediate; scripts/render-final.mjs does the real encode.
Config.setCrf(12);
Config.setOverwriteOutput(true);
