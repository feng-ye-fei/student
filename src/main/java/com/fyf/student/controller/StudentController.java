package com.fyf.student.controller;

import com.baomidou.mybatisplus.core.conditions.query.LambdaQueryWrapper;
import com.fyf.student.pojo.Student;
import com.fyf.student.service.StudentService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;

import java.util.List;

/**
 * @author fyf
 * @Description
 * @create 2026-06-09 18:08
 */
// 标识这是接口控制器，返回JSON数据
@RestController
// 统一接口前缀
@RequestMapping("/student")
//跨域注解
@CrossOrigin(origins = "*")
public class StudentController {
    //REST 规范：
    //查询：GET
    //新增：POST
    //全量修改：PUT
    //删除：DELETE

    // 注入业务层
    @Autowired
    private StudentService studentService;

    // 1. 查询所有学生 GET /student/list
    //声明一个 GET 请求的接口，地址是 /student/list

    /**
     * 条件查询列表
     * @param name 姓名关键词（可选，null则不筛选）
     * @param sno  学号关键词（可选，null则不筛选）
     * @return 匹配的学生集合
     */
    @GetMapping("/list")
    public List<Student> getList(
            //@RequestParam：接收前端地址栏传过来的参数
            //required = false：非必传
            @RequestParam(required = false) String name,
            @RequestParam(required = false) String sno
    ) {
        //LambdaQueryWrapper 条件构造器，它是用来拼接查询规则的工具
        LambdaQueryWrapper<Student> wrapper = new LambdaQueryWrapper<>();
        // 判断姓名参数是否有值，有值就拼接模糊查询条件
        //!name.trim().isEmpty()：去掉字符串前后空格后，判断是不是空串
        if (name != null && !name.trim().isEmpty()) {
            wrapper.like(Student::getName, name.trim());
        }
        // 判断学号参数是否有值，有值拼接模糊查询条件
        if(sno != null && !sno.trim().isEmpty()){
            wrapper.like(Student::getSno, sno.trim());
        }


        // 把条件交给Service里的list方法，执行查询，返回结果集合
        return studentService.list(wrapper);
    }

    // 2. 根据ID查询单个学生 GET /student/1
    @GetMapping("/{id}")
    public Student getOne(@PathVariable Integer id) {
        //@PathVariable：抓取 URL 路径里的数字 id
        return studentService.getById(id);
    }

    // 3. 新增学生 POST /student 前端传JSON参数
    @PostMapping
    public String addStudent(@RequestBody Student student) {
        //@RequestBody：接收前端 Post/Put 提交的 JSON 表单数据
        boolean flag = studentService.save(student);
        return flag ? "新增成功" : "新增失败";
    }

    // 4. 修改学生 PUT /student 传带id的完整JSON
    @PutMapping
    public String updateStudent(@RequestBody Student student) {
        //@RequestBody：接收前端 Post/Put 提交的 JSON 表单数据
        boolean flag = studentService.updateById(student);
        return flag ? "修改成功" : "修改失败";
    }

    // 5. 根据ID删除学生 DELETE /student/1
    @DeleteMapping("/{id}")
    public String deleteStudent(@PathVariable Integer id) {
        //@PathVariable：抓取 URL 路径里的数字 id
        boolean flag = studentService.removeById(id);
        return flag ? "删除成功" : "删除失败";
    }

}
