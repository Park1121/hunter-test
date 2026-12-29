// Macht die Geraete-Funktionen fuer die App sichtbar (window.Capacitor.Plugins.*)
import {Capacitor} from '@capacitor/core';
import {LocalNotifications} from '@capacitor/local-notifications';
import {Haptics} from '@capacitor/haptics';
import {Filesystem} from '@capacitor/filesystem';
import {App} from '@capacitor/app';
import {SplashScreen} from '@capacitor/splash-screen';
import {Health} from '@capgo/capacitor-health';
import {Purchases} from '@revenuecat/purchases-capacitor';
import {Printer} from '@capgo/capacitor-printer';
window.Capacitor=window.Capacitor||Capacitor;
window.Capacitor.Plugins=Object.assign(window.Capacitor.Plugins||{},{LocalNotifications,Haptics,Filesystem,App,SplashScreen,Health,Purchases,Printer});
