/* SPDX-License-Identifier: GPL-3.0-only
 * Host-only checks for RAVE 93's 128-step sequencer. No FM-1 hardware required.
 * gcc -std=c11 -O1 -g -fsanitize=address -I platform tests/seq128_host_test.c -o /tmp/rave93-test
 */
#include <assert.h>
#include <stdio.h>
#include <string.h>
#include "../src/main.c"

/* Use the actual platform renderer and oscillator helpers; mock the panel and
 * persistent storage only. */
typedef struct {
 uint8_t h,pad,first,last;
 const uint8_t *adv,*bw;
 const uint16_t *off;
 const uint8_t *data;
} felucca_font_t;
#include "../platform/gen/felucca_font.h"
static void fmt_int(char *b,int32_t n){snprintf(b,12,"%d",(int)n);}
#include "../platform/common.c"

static uint32_t input_keys,input_buttons,now_ms_test;
static int turns[ENC_COUNT];
static uint8_t saved[SETTINGS_MAX];
static uint32_t saved_size;
uint32_t millis(void){return now_ms_test;}
uint32_t keys(void){return input_keys;}
int button_pressed(int b){return (input_buttons>>b)&1u;}
int32_t encoder(int e){int n=turns[e];turns[e]=0;return n;}
void led_button(int b,int on){(void)b;(void)on;}
int settings_load(void *p,uint32_t n){
 if(n!=saved_size)return -1;
 memcpy(p,saved,n);return 0;
}
int settings_save(const void *p,uint32_t n){
 if(n>sizeof saved)return -1;
 memcpy(saved,p,n);saved_size=n;return 0;
}
static void ui(void){now_ms_test+=60;loop();input_buttons=0;}
static void press(int b){input_buttons=1u<<b;ui();}
static void turn(int e,int d){turns[e]=d;ui();}
static void shot(const char *path){
 FILE *f=fopen(path,"wb");assert(f);fprintf(f,"P6\n240 240\n255\n");
 for(int j=0;j<240*240;j++){uint16_t c=fb_swap(fb[j]);uint8_t rgb[3]={(uint8_t)(((c>>11)&31)*255/31),(uint8_t)(((c>>5)&63)*255/63),(uint8_t)((c&31)*255/31)};fwrite(rgb,1,3,f);}
 fclose(f);
}
static void play_test(int len,int sw){
 int32_t out[24000]={0};
 memset((void*)pattern,0,sizeof pattern);
 memset(v,0,sizeof v);
 pattern_length=len;
 bpm=170;swing=sw;seqpatch[1]=12;muted=0;held=0;tone_mode=0;run=0;
 audio(out,1);
 pattern[1][len-1]=packstep(60,1);
 run=1;
 uint32_t frames=SAMPLE_RATE*60u/(4u*bpm),delta=frames*sw/100u;
 for(int j=0;j<=len;j++){
  int expected=j%len;
  memset(out,0,sizeof out);audio(out,1);
  assert(playhead==expected);
  if(j==len-1){int heard=0;for(int k=0;k<NVOICE;k++)if(v[k].active&&v[k].key==28)heard=1;assert(heard);}
  uint32_t n=(expected&1)?frames-delta:frames+delta;
  memset(out,0,sizeof out);audio(out,n-1);
  assert(playhead==expected);
 }
 run=0;audio(out,1);assert(playhead==-1);
}
int main(int argc,char **argv){
 assert(NS==128&&SLOTS==8);
 assert(sizeof(Storage)<=SETTINGS_MAX);
 printf("Settings capacity: %zu / %u bytes\n",sizeof(Storage),SETTINGS_MAX);
 assert(sizeof(LegacyStorage)==3476);
 /* v1.1.2 migration: preserve patch edits, analogue settings and all old notes. */
 LegacyStorage old={0};old.magic=LEGACY_MAGIC;
 old.tones[3]=(SavedTone){1,30,80,85,40,0,100,95,0,{4,5,6,7}};
 old.synth[0].valid=1;old.synth[0].a=analog_patches[0].a;
 old.patterns[3].valid=1;old.patterns[3].bpm=174;old.patterns[3].swing=10;old.patterns[3].patch[0]=0;old.patterns[3].patch[1]=12;
 old.patterns[3].steps[0][31]=packstep(60,4);old.patterns[3].steps[1][31]=packstep(64,1);
 settings_save(&old,sizeof old);init_storage();
 assert(storage.magic==STORE_MAGIC&&storage.tones[3].valid==1&&storage.synth[0].valid==1);
 assert(storage.patterns[3].valid&&storage.patterns[3].length==32);
 assert(storage.patterns[3].steps[0][31]==old.patterns[3].steps[0][31]);
 assert(storage.patterns[3].steps[1][31]==old.patterns[3].steps[1][31]);
 for(int j=32;j<NS;j++)assert(!storage.patterns[3].steps[0][j]&&!storage.patterns[3].steps[1][j]);
 for(int j=4;j<SLOTS;j++)assert(!storage.patterns[j].valid);
 puts("PASS legacy v1.1.2 migration");
 /* Also exercise the original older-format migration path. */
 OldStorage older={0};older.magic=0x424c3038u;older.tones[0]=old.tones[3];older.patterns[0]=old.patterns[3];
 settings_save(&older,sizeof older);init_storage();assert(storage.tones[0].valid&&storage.patterns[0].length==32&&!storage.synth[0].valid);
 puts("PASS older-format migration");
 saved_size=0;init_storage();for(int j=0;j<SLOTS;j++)assert(!storage.patterns[j].valid);
 setup();now_ms_test=1500;ui();
 press(BTN_SEQ);assert(page==1&&pattern_length==128&&cursor==0);
 for(int j=1;j<4;j++){press(BTN_SEL);assert(cursor==j*32&&lastgrid==j);}
 turn(ENC_SELECT,31);assert(cursor==127);
 input_keys=1u<<7;ui();assert(pattern[0][127]&&((pattern[0][127]&255)-1)==KEY_FIRST_NOTE+7);input_keys=0;ui();
 if(argc>1)shot(argv[1]);
 turn(ENC_SELECT,1);assert(cursor==0);
 turn(ENC_SELECT,-1);assert(cursor==127);
 press(BTN_GLO);assert(page==4);turn(ENC_KNOB4,-5);assert(pattern_length==48&&cursor==47);
 press(BTN_GLO);assert(page==1);press(BTN_SEL);assert(cursor==0);press(BTN_SEL);assert(cursor==32);turn(ENC_SELECT,20);assert(cursor==4);
 press(BTN_GLO);turn(ENC_KNOB4,5);press(BTN_GLO);assert(pattern_length==128&&pattern[0][127]);
 puts("PASS page navigation, final step editing, length selection and hidden-step retention");
 /* Save slot 8 with notes at the new boundary, reload, recall, and validate. */
 press(BTN_SAVE);assert(page==8);turn(ENC_SELECT,-1);assert(store_slot==7);
 press(BTN_REC);assert(store_status==1&&saved_size==sizeof storage);
 if(argc>2)shot(argv[2]);
 memset(&storage,0,sizeof storage);init_storage();assert(storage.patterns[7].valid&&storage.patterns[7].length==128);
 memset((void*)pattern,0,sizeof pattern);pattern_length=16;press(BTN_FX);assert(store_status==2&&pattern_length==128&&pattern[0][127]);
 puts("PASS slot 8 save, simulated restart and recall");
 storage.patterns[7].length=129;assert(!valid_pattern(&storage.patterns[7]));
 puts("PASS rejects invalid stored length");
 play_test(16,0);play_test(48,0);play_test(128,0);play_test(128,25);
 puts("PASS timing, final-step trigger, looping and swing (16, 48 and 128 steps)");
 return 0;
}
