// Standalone proof for the provisional transcription. Input is check.py's
// restricted, comma-free sign index. Run via proof.sh in the private output dir.
#include <cairo-pdf.h>
#include <cairo-ft.h>
#include <algorithm>
#include <array>
#include <fstream>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
using Sign=array<string,15>;
cairo_t* g;
cairo_font_face_t* fonts[5];
constexpr int ink=0x162337,clay=0x914329,paper=0xf8f4eb,muted=0x4e6070,bright=0xfff9ef;
void colour(int c,double a=1){cairo_set_source_rgba(g,(c>>16)/255.,((c>>8)&255)/255.,(c&255)/255.,a);}
void box(double x,double y,double w,double h,int c,double a=1){
    colour(c,a);cairo_rectangle(g,x,y,w,h);cairo_fill(g);
}
void text(string s,double x,double y,double size,int face,int c,bool centered=false,double maxw=1250){
    colour(c);cairo_set_font_face(g,fonts[face]);cairo_set_font_size(g,size);
    cairo_text_extents_t e;cairo_text_extents(g,s.c_str(),&e);
    if(e.width>maxw)throw runtime_error("Too wide: "+s);
    if(centered)x-=e.x_bearing+e.width/2;
    cairo_move_to(g,x,y);cairo_show_text(g,s.c_str());
}
int main(){
    FT_Library ft;FT_Init_FreeType(&ft);
    const char* paths[]={"../../../firmament-sans/scholar/fonts/FirmamentSans-Regular.ttf",
        "../flood-light/fonts/title.ttf","../flood-light/fonts/record.ttf","NotoSansCuneiform.ttf",
        "../../../firmament-sans/scholar/fonts/FirmamentSans-Italic.ttf"};
    for(int i=0;i<5;i++){
        FT_Face f;
        if(FT_New_Face(ft,paths[i],0,&f))throw runtime_error(paths[i]);
        fonts[i]=cairo_ft_font_face_create_for_ft_face(f,0);
    }
    vector<vector<Sign>> lines;
    ifstream data("signs.csv");string s;getline(data,s);
    while(getline(data,s)){
        istringstream fields(s);Sign sign;
        for(auto& value:sign)if(!getline(fields,value,','))throw runtime_error("Invalid sign");
        if(sign[5]=="1")lines.emplace_back();
        lines.back().push_back(sign);
    }
    if(lines.size()!=6)throw runtime_error("Expected six lines");
    auto scan=cairo_image_surface_create_from_png("detail-245.png");
    if(cairo_surface_status(scan))throw runtime_error("Missing scan");
    auto pdf=cairo_pdf_surface_create("Tablet-XI.pdf",1008,920);
    cairo_pdf_surface_set_metadata(pdf,CAIRO_PDF_METADATA_TITLE,"Tablet XI | BM 35380 | Sign review");
    g=cairo_create(pdf);cairo_scale(g,.72,.72);
    for(int page=0;page<2;page++){
        box(0,0,1400,1280,paper);box(0,0,1400,154,ink);
        text("WHEEL OF HEAVEN    /    AKKADIAN                                     PROVISIONAL",62,45,16,2,0xa1dacf);
        text("Gilgamesh   /   Tablet XI",59,112,49,1,bright);
        text("BM 35380    •    OBVERSE    i",997,73,18,2,bright);
        text(page?"Lines 22–24":"Lines 19–21",997,112,29,0,0xf6c393);
        for(int j=0;j<3;j++){
            int n=3*page+j;
            auto& row=lines[n];auto& first=row.front();
            double y=186+310*j;
            text("XI   "+to_string(19+n),62,y+27,26,1,clay);
            text("i "+first[3],63,y+57,19,2,muted);
            // Keep surrounding marks faint to avoid cutting into sloping signs.
            double cy=(stod(first[12])+stod(first[13]))/2;
            cairo_save(g);cairo_rectangle(g,186,y-3,1148,90);cairo_clip(g);
            cairo_translate(g,186,y+42);cairo_scale(g,.49,.49);
            cairo_set_source_surface(g,scan,0,-cy);
            cairo_pattern_set_filter(cairo_get_source(g),CAIRO_FILTER_BEST);cairo_paint(g);
            cairo_restore(g);
            box(186,y-3,1148,12,paper,.8);box(186,y+76,1148,11,paper,.8);
            if(n==5){
                box(186+.49*1135,y-3,1148-.49*1135,90,paper,.9);
                text("Start of the following clause",872,y+49,19,0,muted);
            }
            text("SIGN",62,y+160,16,2,muted);
            text("VALUE",62,y+207,16,2,muted);
            text("CODE",62,y+244,16,2,muted);
            for(size_t i=0;i<row.size();i++){
                auto& sign=row[i];
                double x=186+76.5*(i+.5);
                bool odd=stoi(sign[4])%2;
                if(odd)box(x-38.25,y+104,76.5,156,0xece6d9);
                text(sign[8],x,y+163,31,3,ink,true,76);
                text(sign[6],x,y+207,23,4,clay,true,75);
                text(sign[9],x,y+244,14,2,muted,true,76);
            }
            box(62,y+284,1272,1,0xcbc4b2);
        }
        text("Haupt, Das babylonische Nimrodepos (1891), no. 60, p. 121    /    Hand copy above each row",62,1145,21,0,ink);
        text("Noto Sans Cuneiform shows sign identities. Shapes differ from the copy. Shading groups words and braces mark determinatives.",62,1184,19,0,muted);
        text("Pending independent collation    /    British Museum, Sp II 960",62,1235,17,2,clay);
        text(to_string(page+1)+" / 2",1266,1235,17,2,ink);
        cairo_show_page(g);
    }
    if(cairo_status(g))throw runtime_error(cairo_status_to_string(cairo_status(g)));
    cairo_destroy(g);cairo_surface_finish(pdf);
    if(cairo_surface_status(pdf))throw runtime_error("PDF write failed");
    cairo_surface_destroy(pdf);
}
